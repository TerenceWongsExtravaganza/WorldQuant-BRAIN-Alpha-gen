import contextlib

import getpass
import json
import logging
import os
import tempfile
import threading
import time
from functools import partial
from multiprocessing.pool import ThreadPool
from pathlib import Path
from typing import Callable, Literal, Optional, Union
from urllib.parse import urljoin

import pandas as pd
import requests
import tqdm
from helpful_functions import (
    expand_dict_columns,
    save_pnl,
    save_simulation_result,
    save_yearly_stats,
)

DEV = False

_UNSET = object()

Category = Optional[
    Literal[
        "PRICE_REVERSION",
        "PRICE_MOMENTUM",
        "VOLUME",
        "FUNDAMENTAL",
        "ANALYST",
        "PRICE_VOLUME",
        "RELATION",
        "SENTIMENT",
    ]
]


class SingleSession(requests.Session):
    _instance = None
    _lock = threading.Lock()
    _relogin_lock = threading.Lock()
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, *args, **kwargs):
        if not self._initialized:
            super(SingleSession, self).__init__(*args, **kwargs)
            self._initialized = True

    def get_relogin_lock(self):
        return self._relogin_lock


def setup_logger() -> logging.Logger:
    """
    This function sets up a logger that writes log messages to the console and,
    if the global variable DEV is set to True, also to a file named 'ace.log'.

    Returns:
        logger (logging.Logger): The configured logger object.

    The logger's name is set to 'ace.log'. The level of the logger and the console handler
    is set to INFO if DEV is True, and WARNING otherwise. The format for the log messages
    is: 'asctime' - 'name' - 'levelname' - 'message'.
    """
    logger = logging.getLogger("ace")
    level = logging.DEBUG if DEV else logging.INFO

    logger.setLevel(level)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)

    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    file_handler = logging.FileHandler("ace.log")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


logger = setup_logger()


DEFAULT_CONFIG = {
    "get_pnl": False,
    "get_stats": False,
    "save_pnl_file": False,
    "save_stats_file": False,
    "save_result_file": False,
    "check_submission": False,
    "check_self_corr": False,
    "check_prod_corr": False,
}

brain_api_url = os.environ.get("BRAIN_API_URL", "https://api.worldquantbrain.com")
DEFAULT_SESSION_FILE = os.path.join(
    os.path.expanduser("~"),
    "secrets",
    "platform-brain-session.json",
)
MIN_REUSABLE_SESSION_SECONDS = 60
# Re-ask BRAIN for the session expiry only within this many seconds of it.
SESSION_RECHECK_MARGIN_SECONDS = 300
DEFAULT_PERSONA_AUTH_TIMEOUT_SECONDS = 600
DEFAULT_PERSONA_POLL_SECONDS = 5
DOCUMENTATION_SESSION_PATH = Path("/absolute/private/path")


def get_session_file_path() -> Path:
    """Return the configured path for persisted BRAIN session cookies."""

    configured_path = os.environ.get("BRAIN_SESSION_FILE", "").strip()
    if not configured_path:
        return Path(DEFAULT_SESSION_FILE)

    session_file = Path(configured_path).expanduser()
    if (
        session_file == DOCUMENTATION_SESSION_PATH
        or DOCUMENTATION_SESSION_PATH in session_file.parents
    ):
        logger.warning(
            "Ignoring placeholder BRAIN_SESSION_FILE=%s; using secure default %s",
            session_file,
            DEFAULT_SESSION_FILE,
        )
        return Path(DEFAULT_SESSION_FILE)
    return session_file


def save_session_state(s: requests.Session) -> Path:
    """Persist BRAIN session cookies atomically with owner-only permissions.

    The file contains authentication cookies and must be protected like a
    password. Basic-auth credentials are deliberately not persisted here.
    """

    session_file = get_session_file_path()
    session_file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        os.chmod(session_file.parent, 0o700)
    except OSError:
        logger.warning("Could not restrict permissions on %s", session_file.parent)

    cookies = []
    for cookie in s.cookies:
        cookies.append(
            {
                "name": cookie.name,
                "value": cookie.value,
                "domain": cookie.domain,
                "path": cookie.path,
                "secure": cookie.secure,
                "expires": cookie.expires,
                "rest": dict(cookie._rest),
            }
        )

    state = {
        "version": 1,
        "brain_api_url": brain_api_url,
        "saved_at": int(time.time()),
        "cookies": cookies,
    }

    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=session_file.parent,
            prefix=f".{session_file.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            json.dump(state, temporary_file)
            temporary_file.flush()
            os.fsync(temporary_file.fileno())
        os.chmod(temporary_path, 0o600)
        os.replace(temporary_path, session_file)
        os.chmod(session_file, 0o600)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()

    logger.info("Saved reusable BRAIN session to %s", session_file)
    return session_file


def load_session_state(s: requests.Session) -> bool:
    """Load persisted cookies into a session without assuming they are valid."""

    session_file = get_session_file_path()
    if not session_file.is_file():
        return False

    try:
        state = json.loads(session_file.read_text(encoding="utf-8"))
        if state.get("version") != 1:
            logger.warning("Ignoring unsupported BRAIN session file version")
            return False
        if state.get("brain_api_url") != brain_api_url:
            logger.warning("Ignoring BRAIN session saved for a different API URL")
            return False
        cookies = state.get("cookies")
        if not isinstance(cookies, list) or not cookies:
            return False

        s.cookies.clear()
        for cookie_data in cookies:
            cookie = requests.cookies.create_cookie(
                name=cookie_data["name"],
                value=cookie_data["value"],
                domain=cookie_data.get("domain", ""),
                path=cookie_data.get("path", "/"),
                secure=bool(cookie_data.get("secure", False)),
                expires=cookie_data.get("expires"),
                rest=cookie_data.get("rest") or {},
            )
            s.cookies.set_cookie(cookie)
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        logger.warning("Could not load saved BRAIN session from %s: %s", session_file, exc)
        s.cookies.clear()
        return False

    return True


def clear_session_state() -> None:
    """Remove the persisted session after it is known to be unusable."""

    session_file = get_session_file_path()
    try:
        session_file.unlink(missing_ok=True)
    except OSError as exc:
        logger.warning("Could not remove expired BRAIN session %s: %s", session_file, exc)


def _get_positive_float_environment(name: str, default: float) -> float:
    value = os.environ.get(name)
    if value is None:
        return default
    try:
        parsed = float(value)
    except ValueError:
        logger.warning("Ignoring invalid %s=%r", name, value)
        return default
    if parsed <= 0:
        logger.warning("Ignoring non-positive %s=%r", name, value)
        return default
    return parsed


def _create_telegram_auth_bot():
    """Create the configured Telegram notifier, or return None."""

    if not (
        os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        and os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    ):
        return None
    try:
        from telegram_bot import BrainTelegramBot, TelegramBotConfig

        return BrainTelegramBot(TelegramBotConfig.from_env())
    except Exception as exc:
        logger.warning("Telegram authentication notifications are unavailable: %s", exc)
        return None


def _complete_persona_authentication(
    s: SingleSession,
    authentication_response: requests.Response,
) -> None:
    """Complete a Persona challenge through Telegram or terminal fallback."""

    location = authentication_response.headers.get("Location")
    if not location:
        raise requests.RequestException(
            "BRAIN Persona authentication response did not include a Location header"
        )
    authentication_url = urljoin(authentication_response.url, location)
    telegram_bot = _create_telegram_auth_bot()

    if telegram_bot is not None:
        try:
            telegram_bot.send_authentication_link(
                authentication_url,
                wait_for_confirmation=False,
            )
        except Exception as exc:
            logger.warning(
                "Could not send BRAIN authentication link through Telegram: %s. "
                "Falling back to terminal.",
                exc,
            )
            telegram_bot = None

    if telegram_bot is None:
        print(
            "Complete biometrics authentication and press Enter to continue:\n"
            + authentication_url
            + "\n"
        )
        while True:
            input()
            result = s.post(authentication_url)
            if result.status_code == requests.status_codes.codes.created:
                return
            print(
                "Biometrics authentication is not complete. "
                "Please finish verification and press Enter to retry."
            )

    timeout = _get_positive_float_environment(
        "BRAIN_PERSONA_AUTH_TIMEOUT_SECONDS",
        DEFAULT_PERSONA_AUTH_TIMEOUT_SECONDS,
    )
    default_poll_interval = _get_positive_float_environment(
        "BRAIN_PERSONA_POLL_SECONDS",
        DEFAULT_PERSONA_POLL_SECONDS,
    )
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        result = s.post(authentication_url)
        if result.status_code == requests.status_codes.codes.created:
            try:
                telegram_bot.send_message(
                    "WorldQuant BRAIN authentication completed successfully. "
                    "The refreshed session has been linked to this automation."
                )
            except Exception as exc:
                logger.warning("Could not send Telegram success notification: %s", exc)
            return

        retry_after = result.headers.get("Retry-After")
        try:
            poll_interval = float(retry_after) if retry_after else default_poll_interval
        except ValueError:
            poll_interval = default_poll_interval
        remaining = deadline - time.monotonic()
        if remaining > 0:
            time.sleep(min(max(poll_interval, 0.25), remaining))

    try:
        telegram_bot.send_message(
            "WorldQuant BRAIN authentication timed out. "
            "Run the ACE task again to receive a new authentication link."
        )
    except Exception as exc:
        logger.warning("Could not send Telegram timeout notification: %s", exc)
    raise TimeoutError(
        f"BRAIN Persona authentication was not completed within {timeout:g} seconds"
    )


def get_credentials() -> tuple[str, str]:
    """
    Retrieve or prompt for platform credentials.

    This function attempts to read credentials from a JSON file in the user's home directory.
    If the file doesn't exist or is empty, it prompts the user to enter credentials and saves them.

    Returns:
        tuple: A tuple containing the email and password.

    Raises:
        json.JSONDecodeError: If the credentials file exists but contains invalid JSON.
    """

    credential_email = os.environ.get("BRAIN_CREDENTIAL_EMAIL")
    credential_password = os.environ.get("BRAIN_CREDENTIAL_PASSWORD")

    credentials_folder_path = os.path.join(os.path.expanduser("~"), "secrets")
    credentials_file_path = os.path.join(credentials_folder_path, "platform-brain.json")

    if Path(credentials_file_path).exists() and os.path.getsize(credentials_file_path) > 2:
        with open(credentials_file_path) as file:
            data = json.loads(file.read())
    else:
        os.makedirs(credentials_folder_path, exist_ok=True)
        if credential_email and credential_password:
            email = credential_email
            password = credential_password
        else:
            email = input("Email:\n")
            password = getpass.getpass(prompt="Password:")
        data = {"email": email, "password": password}
        with open(credentials_file_path, "w") as file:
            json.dump(data, file)
    return (data["email"], data["password"])


def start_session(force_relogin: bool = False) -> SingleSession:
    """
    Start a new session with the WorldQuant BRAIN platform.

    This function authenticates the user, handles biometric authentication if required,
    and creates a new session.

    Returns:
        SingleSession: An authenticated session object.

    Raises:
        requests.exceptions.RequestException: If there's an error during the authentication process.
    """

    s = SingleSession()

    if force_relogin:
        clear_session_state()
        s.cookies.clear()
    elif load_session_state(s):
        remaining_seconds = check_session_timeout(s)
        if remaining_seconds > MIN_REUSABLE_SESSION_SECONDS:
            logger.info(
                "Reusing saved BRAIN session (%s seconds remaining)",
                remaining_seconds,
            )
            return s
        logger.info("Saved BRAIN session is expired or near expiry")
        clear_session_state()
        s.cookies.clear()

    s.auth = get_credentials()
    r = s.post(brain_api_url + "/authentication")
    logger.debug(f"New session created (ID: {id(s)}) with authentication response: {r.status_code}, {r.json()}")
    if r.status_code == requests.status_codes.codes.unauthorized:
        if r.headers.get("WWW-Authenticate") == "persona":
            _complete_persona_authentication(s, r)
            save_session_state(s)
        else:
            logger.error("\nIncorrect email or password\n")
            clear_session_state()
            with open(
                os.path.join(os.path.expanduser("~"), "secrets/platform-brain.json"),
                "w",
            ) as file:
                json.dump({}, file)
            return start_session(force_relogin=True)
    else:
        r.raise_for_status()
        save_session_state(s)
    return s


def check_session_timeout(s: SingleSession) -> int:
    """
    Check if the current session has timed out.

    Args:
        s (SingleSession): The current session object.

    Returns:
        int: The number of seconds until the session expires, or 0 if the session has expired or an error occurred.
    """

    authentication_url = brain_api_url + "/authentication"
    # A rate-limited or flaky answer is not an expired session: treating it
    # as one forced a needless re-login (and a biometric prompt) while many
    # simulation threads were polling. Retry those; only a 401/403 or a
    # readable expiry decides.
    empty_answers = 0
    for attempt in range(5):
        try:
            response = s.get(authentication_url)
        except Exception as exc:
            logger.warning("Session check failed (%s); retrying", exc)
            time.sleep(2 * (attempt + 1))
            continue
        if response.status_code in (401, 403):
            return 0
        # A logged-out session gets 204 with an empty body; twice in a row
        # is taken as logged out rather than a glitch.
        if response.status_code == 204:
            empty_answers += 1
            if empty_answers >= 2:
                return 0
            time.sleep(1)
            continue
        try:
            result = response.json()["token"]["expiry"]
            logger.debug(f"Session (ID: {id(s)}) timeout check result: {result}")
            return result
        except Exception:
            retry_after = response.headers.get("Retry-After")
            try:
                wait = float(retry_after) if retry_after else 2.0 * (attempt + 1)
            except ValueError:
                wait = 2.0 * (attempt + 1)
            logger.warning(
                "Session check returned status %s without an expiry; retrying in %.0fs",
                response.status_code,
                wait,
            )
            time.sleep(min(max(wait, 0.5), 30))
    return 0


def generate_alpha(
    regular: Optional[str] = None,
    selection: Optional[str] = None,
    combo: Optional[str] = None,
    alpha_type: Literal["REGULAR", "SUPER"] = "REGULAR",
    region: str = "USA",
    universe: str = "TOP3000",
    delay: Literal[0, 1] = 1,
    decay: int = 0,
    neutralization: str = "INDUSTRY",
    truncation: float = 0.08,
    pasteurization: Literal["ON", "OFF"] = "ON",
    test_period: str = "P0Y0M0D",
    unit_handling: Literal["VERIFY"] = "VERIFY",
    nan_handling: Literal["ON", "OFF"] = "OFF",
    max_trade: Literal["ON", "OFF"] = "OFF",
    selection_handling: str = "POSITIVE",
    selection_limit: int = 100,
    visualization: bool = False,
) -> dict:
    """
    Generate an alpha dictionary for simulation. If alpha_type='REGULAR',
    function generates alpha dictionary using regular input. If alpha_type='SUPER',
    function generates alpha dictionary using selection and combo inputs.

    Args:
        regular (str, optional): The regular alpha expression.
        selection (str, optional): The selection expression for super alphas.
        combo (str, optional): The combo expression for super alphas.
        alpha_type (str, optional): The type of alpha ("REGULAR" or "SUPER"). Defaults to "REGULAR".
        region (str, optional): The region for the alpha. Defaults to "USA".
        universe (str, optional): The universe for the alpha. Defaults to "TOP3000".
        delay (int, optional): The delay for the alpha. Defaults to 1.
        decay (int, optional): The decay for the alpha. Defaults to 0.
        neutralization (str, optional): The neutralization method. Defaults to "INDUSTRY".
        truncation (float, optional): The truncation value. Defaults to 0.08.
        pasteurization (str, optional): The pasteurization setting. Defaults to "ON".
        test_period (str, optional): The test period. Defaults to "P0Y0M0D".
        unit_handling (str, optional): The unit handling method. Defaults to "VERIFY".
        nan_handling (str, optional): The NaN handling method. Defaults to "OFF".
        max_trade (str, optional): The max trade method. Defaults to "OFF".
        selection_handling (str, optional): The selection handling method for super alphas. Defaults to "POSITIVE".
        selection_limit (int, optional): The selection limit for super alphas. Defaults to 100.
        visualization (bool, optional): Whether to include visualization. Defaults to False.

    Returns:
        dict: A dictionary containing the alpha configuration for simulation.

    Raises:
        ValueError: If an invalid alpha_type is provided.
    """

    settings = {
        "instrumentType": "EQUITY",
        "region": region,
        "universe": universe,
        "delay": delay,
        "decay": decay,
        "neutralization": neutralization,
        "truncation": truncation,
        "pasteurization": pasteurization,
        "testPeriod": test_period,
        "unitHandling": unit_handling,
        "nanHandling": nan_handling,
        "maxTrade": max_trade,
        "language": "FASTEXPR",
        "visualization": visualization,
    }
    if alpha_type == "REGULAR":
        simulation_data = {
            "type": alpha_type,
            "settings": settings,
            "regular": regular,
        }
    elif alpha_type == "SUPER":
        simulation_data = {
            "type": alpha_type,
            "settings": {
                **settings,
                "selectionHandling": selection_handling,
                "selectionLimit": selection_limit,
            },
            "combo": combo,
            "selection": selection,
        }
    else:
        logger.error("alpha_type should be REGULAR or SUPER")
        return {}
    return simulation_data


def check_session_and_relogin(s: SingleSession) -> SingleSession:
    """
    Checks for session timeout and if less than 60 seconds are remaining,
    it attempts to start a new session.

    Parameters:
        s (SingleSession): The current session object.

    Returns:
        s (SingleSession): The original session object if it hasn't timed out,
        otherwise a new session object.

    If the remaining session time is less than 60 seconds, the function
    attempts to start a new session using the `start_session()` function.
    If `start_session()` fails on the first attempt, it waits for 100 seconds
    and then tries again. The function then returns the new session object.
    """
    with s.get_relogin_lock():
        # Every alpha's stats call comes through here; asking BRAIN each time
        # (dozens of calls a second at full concurrency) gets rate-limited.
        # Reuse the expiry BRAIN last reported until it is near.
        known_until = getattr(s, "_known_valid_until", 0.0)
        if known_until - time.monotonic() > SESSION_RECHECK_MARGIN_SECONDS:
            return s
        remaining = check_session_timeout(s)
        if remaining >= MIN_REUSABLE_SESSION_SECONDS:
            try:
                s._known_valid_until = time.monotonic() + float(remaining)
            except (TypeError, ValueError, AttributeError):
                pass
        if remaining < MIN_REUSABLE_SESSION_SECONDS:
            logger.debug("Session has less than %s seconds remaining", MIN_REUSABLE_SESSION_SECONDS)
            try:
                s = start_session(force_relogin=True)
            except Exception:
                logger.info('Trying re-login, wait 100 seconds')
                time.sleep(100)
                s = start_session(force_relogin=True)
        logger.debug(f"Session (ID: {id(s)}) after check and relogin")
    return s


# How often, and how far apart, to ask again when BRAIN reports every slot busy.
SLOT_BUSY_RETRIES = 10
SLOT_BUSY_WAIT_SECONDS = 15


def _simulation_slot(s: SingleSession):
    """The shared limit on running simulations, when the caller set one.

    Overlapping calls each start their own threads, so without a shared limit
    they could exceed BRAIN's slots and have simulations refused.
    """
    return getattr(s, "_simulation_gate", None) or contextlib.nullcontext()


def start_simulation(s: SingleSession, simulate_data: Union[list[dict], dict]) -> requests.Response:
    """
    Start a simulation with the provided simulation data.

    Args:
        s (SingleSession): An authenticated session object.
        simulate_data (dict): A dictionary containing the simulation parameters.

    Returns:
        requests.Response: The response object from the simulation start request.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """
    simulate_response = s.post(brain_api_url + "/simulations", json=simulate_data)
    # BRAIN can take a moment to release a slot after a batch ends or breaks,
    # so wait for it rather than losing the simulation.
    for _ in range(SLOT_BUSY_RETRIES):
        if (
            simulate_response.status_code // 100 == 2
            or "CONCURRENT_SIMULATION_LIMIT" not in simulate_response.text
        ):
            break
        time.sleep(SLOT_BUSY_WAIT_SECONDS)
        simulate_response = s.post(brain_api_url + "/simulations", json=simulate_data)
    return simulate_response


def simulation_progress(
    s: SingleSession,
    simulate_response: requests.Response,
) -> dict:
    """
    Monitor the progress of a simulation and return the result when complete.

    Args:
        s (SingleSession): An authenticated session object.
        simulate_response (requests.Response): The response from starting the simulation.

    Returns:
        dict: A dictionary containing the completion status and simulation result.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API requests.
    """
    if simulate_response.status_code // 100 != 2:
        logger.warning(f'Simulation failed. {simulate_response.text}, Status code: {simulate_response.status_code}')
        return {"completed": False, "result": {}}

    simulation_progress_url = simulate_response.headers["Location"]
    error_flag = False
    retry_count = 0
    deadline = time.monotonic() + SIMULATION_TIMEOUT_SECONDS
    while True:
        if time.monotonic() > deadline:
            logger.error(f"Simulation {simulation_progress_url} never finished; giving up")
            return {"completed": False, "result": {}}
        simulation_progress_response = s.get(simulation_progress_url)
        if simulation_progress_response.status_code // 100 != 2:
            logger.error(
                f'Simulation {simulation_progress_url}, Status code: {simulation_progress_response.status_code}, Retry'
            )
            time.sleep(30)
            retry_count += 1
            if retry_count <= 2:
                continue
            else:
                logger.error(
                    f'Simulation {simulation_progress_url} failed, Status code: {simulation_progress_response.status_code}'
                )
                error_flag = True
                break
        if simulation_progress_response.headers.get("Retry-After", 0) == 0:
            if simulation_progress_response.json().get("status", "ERROR") == "ERROR":
                error_flag = True
            break

        time.sleep(float(simulation_progress_response.headers["Retry-After"]))

    if error_flag:
        logger.error(f"Simulation failed. {simulation_progress_response.json()}")
        return {"completed": False, "result": {}}

    alpha = simulation_progress_response.json().get("alpha", 0)
    if alpha == 0:
        logger.warning(
            f'Simulation {simulation_progress_response.json().get("id")} failed. {simulation_progress_response.json()}'
        )
        return {"completed": False, "result": {}}
    simulation_result = get_simulation_result_json(s, alpha)
    if len(simulation_result) == 0:
        return {"completed": False, "result": {}}
    return {"completed": True, "result": simulation_result}


def get_simulation_result_json(s: SingleSession, alpha_id: str) -> dict:
    """
    Retrieve the full simulation result for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        dict: A dictionary containing the full simulation result.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """
    if alpha_id is None:
        return {}
    while True:
        result = s.get(brain_api_url + "/alphas/" + alpha_id)
        if "retry-after" in result.headers:
            time.sleep(float(result.headers["Retry-After"]))
        else:
            break
    try:
        return result.json()
    except Exception:
        logger.error(f"alpha_id {alpha_id}, {result.headers}, {result.text}, {result.status_code}")
        return {}
    return s.get(brain_api_url + "/alphas/" + alpha_id).json()


def multisimulation_progress(
    s: SingleSession,
    simulate_response: requests.Response,
) -> dict:
    """
    Monitor the progress of multiple simulations and return the results when complete.

    Args:
        s (SingleSession): An authenticated session object.
        simulate_response (requests.Response): The response from starting the simulations.

    Returns:
        dict: A dictionary containing the completion status and simulation results.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API requests.
    """
    if simulate_response.status_code // 100 != 2:
        logger.warning(f'Simulation failed. {simulate_response.text}, Status code: {simulate_response.status_code}')
        return {"completed": False, "result": {}}

    simulation_progress_url = simulate_response.headers["Location"]
    error_flag = False
    failures = 0
    deadline = time.monotonic() + SIMULATION_TIMEOUT_SECONDS
    while True:
        if time.monotonic() > deadline:
            logger.error(f"Multi-simulation {simulation_progress_url} never finished; giving up")
            return {"completed": False, "result": {}}
        simulation_progress_response = s.get(simulation_progress_url)
        if simulation_progress_response.status_code // 100 != 2:
            # Give up on a batch BRAIN keeps erroring on instead of hanging.
            failures += 1
            if failures > 3:
                logger.error(
                    f"Multi-simulation {simulation_progress_url} failed, "
                    f"status {simulation_progress_response.status_code}"
                )
                return {"completed": False, "result": {}}
            time.sleep(30)
            continue
        if simulation_progress_response.headers.get("Retry-After", 0) == 0:
            if simulation_progress_response.json().get("status", "ERROR") == "ERROR":
                error_flag = True
            break

        time.sleep(float(simulation_progress_response.headers["Retry-After"]))

    children = simulation_progress_response.json().get("children", 0)

    if error_flag:
        if children == 0:
            logger.error(f"Simulation failed. {simulation_progress_response.json()}")
            return {"completed": False, "result": {}}
        for child in children:
            child_progress = s.get(brain_api_url + "/simulations/" + child)
            logger.error(f"Child Simulation failed: {child_progress.json()}")
        return {"completed": False, "result": {}}

    if len(children) == 0:
        logger.warning(
            f'Multi-Simulation {simulation_progress_response.json().get("id")} failed. {simulation_progress_response.json()}'
        )
        return {"completed": False, "result": {}}
    children_list = []
    for child in children:
        child_progress = s.get(brain_api_url + "/simulations/" + child)
        alpha = child_progress.json().get("alpha", 0)
        if alpha == 0:
            logger.warning(f'Child-Simulation {child_progress.json().get("id")} failed. {child_progress.json()}')
            return {"completed": False, "result": {}}
        child_result = get_simulation_result_json(s, alpha)
        children_list.append(child_result)
    return {"completed": True, "result": children_list}


CORRELATION_TIMEOUT_SECONDS = 180.0
# BRAIN occasionally never finishes a simulation. Batches of 10 normally take
# 2 to 9 minutes; past this limit the batch is given up as unresolved.
SIMULATION_TIMEOUT_SECONDS = 1500.0


class CorrelationTimeout(Exception):
    """BRAIN kept answering "retry later" past the correlation time limit."""


def _poll_correlation(s: SingleSession, url: str, timeout: float | None = None):
    """GET a correlation endpoint, honouring Retry-After, up to a time limit.

    BRAIN can answer "try again in 1 second" for hours, so an unbounded loop
    can freeze a whole run. Raises CorrelationTimeout when the limit passes.
    """

    limit = CORRELATION_TIMEOUT_SECONDS if timeout is None else timeout
    deadline = time.monotonic() + limit
    server_errors = 0
    while True:
        result = s.get(url)
        retry_after = result.headers.get("Retry-After")
        if result.status_code == 429 and not retry_after:
            retry_after = "5"
        if result.status_code >= 500 and not retry_after:
            # BRAIN outages answer 500; back off rather than read an error
            # page as "no correlation".
            server_errors += 1
            retry_after = str(min(2 ** server_errors, 30))
        if not retry_after:
            break
        try:
            wait = max(float(retry_after), 0.5)
        except ValueError:
            wait = 1.0
        if time.monotonic() + wait > deadline:
            raise CorrelationTimeout(f"no answer from {url} within {limit:.0f} seconds")
        time.sleep(wait)
    # Only a real JSON answer with a records list counts as a result.
    try:
        body = result.json()
    except ValueError:
        body = None
    if result.status_code != 200 or not isinstance(body, dict) or "records" not in body:
        raise CorrelationTimeout(
            f"unusable answer from {url} (status {result.status_code})"
        )
    return result


def get_daily_pnl(s: SingleSession, alpha_id: str, timeout: float | None = None) -> pd.Series:
    """Daily PnL for an alpha, with the same time limit as correlation calls."""

    body = _poll_correlation(
        s, brain_api_url + "/alphas/" + alpha_id + "/recordsets/daily-pnl", timeout
    ).json()
    columns = [item["name"] for item in body["schema"]["properties"]]
    frame = pd.DataFrame(body["records"], columns=columns)
    return pd.to_numeric(frame["pnl"], errors="coerce").fillna(0.0)


def get_prod_corr(s: SingleSession, alpha_id: str, timeout: float | None = None) -> pd.DataFrame:
    """
    Retrieve the production correlation data for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        pandas.DataFrame: A DataFrame containing the production correlation data.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """

    result = _poll_correlation(
        s, brain_api_url + "/alphas/" + alpha_id + "/correlations/prod", timeout
    )
    if result.json().get("records", 0) == 0:
        logger.warning(f"Failed to get production correlation for alpha_id {alpha_id}. {result.json()}")
        return pd.DataFrame()
    columns = [dct["name"] for dct in result.json()["schema"]["properties"]]
    prod_corr_df = pd.DataFrame(result.json()["records"], columns=columns).assign(alpha_id=alpha_id)
    prod_corr_df["alpha_max_prod_corr"] = result.json()["max"]
    prod_corr_df["alpha_min_prod_corr"] = result.json()["min"]

    return prod_corr_df


def check_prod_corr_test(
    s: SingleSession, alpha_id: str, threshold: float = 0.7, timeout: float | None = None
) -> pd.DataFrame:
    """
    Check if the alpha's production correlation passes a specified threshold.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.
        threshold (float, optional): The correlation threshold. Defaults to 0.7.

    Returns:
        pandas.DataFrame: A DataFrame containing the test result.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """

    try:
        prod_corr_df = get_prod_corr(s, alpha_id, timeout)
    except CorrelationTimeout as exc:
        logger.warning("%s", exc)
        return pd.DataFrame(
            [{"name": "PROD_CORRELATION", "result": "PENDING", "limit": threshold, "value": None, "alpha_id": alpha_id}]
        )
    if prod_corr_df.empty:
        result = [
            {
                "name": "PROD_CORRELATION",
                "result": "NONE",
                "limit": threshold,
                "value": None,
                "alpha_id": alpha_id,
            }
        ]
    else:
        value = prod_corr_df[prod_corr_df.alphas > 0]["max"].max()
        result = [
            {
                "name": "PROD_CORRELATION",
                "result": "PASS" if value <= threshold else "FAIL",
                "limit": threshold,
                "value": value,
                "alpha_id": alpha_id,
            }
        ]
    return pd.DataFrame(result)


def get_self_corr(s: SingleSession, alpha_id: str, timeout: float | None = None) -> pd.DataFrame:
    """
    Retrieve the self-correlation data for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        pandas.DataFrame: A DataFrame containing the self-correlation data.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """

    result = _poll_correlation(
        s, brain_api_url + "/alphas/" + alpha_id + "/correlations/self", timeout
    )
    # An empty records list means no other alphas of yours to compare with:
    # a genuine pass. Unusable answers were already raised as timeouts.
    records_len = len(result.json()["records"])
    if records_len == 0:
        logger.warning(f"No self correlation for alpha_id {alpha_id}")
        return pd.DataFrame()

    columns = [dct["name"] for dct in result.json()["schema"]["properties"]]
    self_corr_df = pd.DataFrame(result.json()["records"], columns=columns).assign(alpha_id=alpha_id)
    self_corr_df["alpha_max_self_corr"] = result.json()["max"]
    self_corr_df["alpha_min_self_corr"] = result.json()["min"]

    return self_corr_df


def check_self_corr_test(
    s: SingleSession, alpha_id: str, threshold: float = 0.7, timeout: float | None = None
) -> pd.DataFrame:
    """
    Check if the alpha's self-correlation passes a specified threshold.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.
        threshold (float, optional): The correlation threshold. Defaults to 0.7.

    Returns:
        pandas.DataFrame: A DataFrame containing the test result.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """

    try:
        self_corr_df = get_self_corr(s, alpha_id, timeout)
    except CorrelationTimeout as exc:
        logger.warning("%s", exc)
        return pd.DataFrame(
            [{"name": "SELF_CORRELATION", "result": "PENDING", "limit": threshold, "value": None, "alpha_id": alpha_id}]
        )
    if self_corr_df.empty:
        result = [
            {
                "name": "SELF_CORRELATION",
                "result": "PASS",
                "limit": threshold,
                "value": 0,
                "alpha_id": alpha_id,
            }
        ]
    else:
        value = self_corr_df["correlation"].max()
        result = [
            {
                "name": "SELF_CORRELATION",
                "result": "PASS" if value < threshold else "FAIL",
                "limit": threshold,
                "value": value,
                "alpha_id": alpha_id,
            }
        ]
    return pd.DataFrame(result)


def get_check_submission(s: SingleSession, alpha_id: str) -> pd.DataFrame:
    """
    Retrieve the submission check results for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        pandas.DataFrame: A DataFrame containing the submission check results.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """

    while True:
        result = s.get(brain_api_url + "/alphas/" + alpha_id + "/check")
        if "retry-after" in result.headers:
            time.sleep(float(result.headers["Retry-After"]))
        else:
            break
    if result.json().get("is", 0) == 0:
        logger.warning(f"Cant check submission alpha_id {alpha_id}. {result.json()}")
        return pd.DataFrame()

    checks_df = pd.DataFrame(result.json()["is"]["checks"]).assign(alpha_id=alpha_id)

    return checks_df


def simulate_multi_alpha(
    s: SingleSession,
    simulate_data_list: list,
) -> list[dict]:
    """
    Simulate a list of alphas using multi-simulation.

    This function checks the session timeout, starts a new session if necessary,
    initiates the simulation, monitors its progress, and sets alpha properties
    upon completion.

    Args:
        s (SingleSession): An authenticated session object.
        simulate_data (dict): A list of dictionaries, each containing the simulation parameters for the alpha.
            These should include all necessary information such as alpha type, settings, and expressions.

    Returns:
        list: A list of dictionaries, each containing:
            - 'alpha_id' (str): The ID of the simulated alpha if successful, None otherwise.
            - 'simulate_data' (dict): The original simulation data provided.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API requests.
    """

    if len(simulate_data_list) == 1:
        return [simulate_single_alpha(s, simulate_data_list[0])]
    with _simulation_slot(s):
        s = check_session_and_relogin(s)
        simulate_response = start_simulation(s, simulate_data_list)
        simulation_result = multisimulation_progress(s, simulate_response)

    if not simulation_result["completed"]:
        return [{"alpha_id": None, "simulate_data": x} for x in simulate_data_list]
    result = [
        {
            "alpha_id": x["id"],
            "simulate_data": {
                "type": x["type"],
                "settings": x["settings"],
                "regular": x["regular"]["code"],
            },
        }
        for x in simulation_result["result"]
    ]
    # _ = [set_alpha_properties(s, x["id"]) for x in simulation_result["result"]]
    return result


def get_specified_alpha_stats(
    s: SingleSession,
    alpha_id: Union[str, None],
    simulate_data: dict,
    get_pnl: bool = False,
    get_stats: bool = False,
    save_pnl_file: bool = False,
    save_stats_file: bool = False,
    save_result_file: bool = False,
    check_submission: bool = False,
    check_self_corr: bool = False,
    check_prod_corr: bool = False,
) -> dict:
    """
    Retrieve and process specified statistics for a given alpha.

    Args:
        s (SingleSession): The authenticated session object.
        alpha_id (str): The ID of the alpha to retrieve statistics for.
        simulate_data (dict): The original simulation data for the alpha.
        get_pnl (bool, optional): Whether to retrieve PnL data. Defaults to False.
        get_stats (bool, optional): Whether to retrieve yearly stats. Defaults to False.
        save_pnl_file (bool, optional): Whether to save PnL data to a file. Defaults to False.
        save_stats_file (bool, optional): Whether to save yearly stats to a file. Defaults to False.
        save_result_file (bool, optional): Whether to save the simulation result to a file. Defaults to False.
        check_submission (bool, optional): Whether to perform submission checks. Defaults to False.
        check_self_corr (bool, optional): Whether to check self-correlation. Defaults to False.
        check_prod_corr (bool, optional): Whether to check production correlation. Defaults to False.

    Returns:
        dict: A dictionary containing various statistics and information about the alpha.

    Raises:
        requests.exceptions.RequestException: If there's an error retrieving data from the API.
    """
    pnl = None
    stats = None
    s = check_session_and_relogin(s)
    logger.debug(f"Session (ID: {id(s)}) used in get_specified_alpha_stats for alpha_id: {alpha_id}")
    if alpha_id is None:
        return {
            "alpha_id": None,
            "simulate_data": simulate_data,
            "is_stats": None,
            "pnl": pnl,
            "stats": stats,
            "is_tests": None,
            "train": None,
            "test": None,
        }

    result = get_simulation_result_json(s, alpha_id)
    try:
        region = result["settings"]["region"]
        is_stats = pd.DataFrame([{key: value for key, value in result['is'].items() if key != 'checks'}]).assign(
            alpha_id=alpha_id
        )
    except Exception as e:
        logger.error(f"Failed to retrieve simulation result for alpha_id {alpha_id}: {result}, {e}")
    train = result["train"]
    test = result["test"]
    is_stats = pd.DataFrame([{key: value for key, value in result["is"].items() if key != "checks"}]).assign(
        alpha_id=alpha_id
    )

    if get_pnl:
        pnl = get_alpha_pnl(s, alpha_id)
        if save_pnl_file:
            save_pnl(pnl, alpha_id, region)

    if get_stats:
        stats = get_alpha_yearly_stats(s, alpha_id)
        if save_stats_file:
            save_yearly_stats(stats, alpha_id, region)

    if save_result_file:
        save_simulation_result(result)

    is_tests = pd.DataFrame(result["is"]["checks"]).assign(alpha_id=alpha_id)

    if check_submission:
        is_tests = get_check_submission(s, alpha_id)

        return {
            "alpha_id": alpha_id,
            "simulate_data": simulate_data,
            "is_stats": is_stats,
            "pnl": pnl,
            "stats": stats,
            "is_tests": is_tests,
            "train": train,
            "test": test,
        }

    if check_self_corr and not check_submission:
        self_corr_test = check_self_corr_test(s, alpha_id)
        is_tests = (
            pd.concat([is_tests, self_corr_test], ignore_index=True)
            .drop_duplicates(subset=["name"], keep="last")
            .reset_index(drop=True)
        )
    if check_prod_corr and not check_submission:
        prod_corr_test = check_prod_corr_test(s, alpha_id)
        is_tests = (
            pd.concat([is_tests, prod_corr_test], ignore_index=True)
            .drop_duplicates(subset=["name"], keep="last")
            .reset_index(drop=True)
        )

    return {
        "alpha_id": alpha_id,
        "simulate_data": simulate_data,
        "is_stats": is_stats,
        "pnl": pnl,
        "stats": stats,
        "is_tests": is_tests,
        "train": train,
        "test": test,
    }


def simulate_single_alpha(
    s: SingleSession,
    simulate_data: dict,
) -> dict:
    """
    Simulate a single alpha using the provided session and simulation data.

    This function checks the session timeout, starts a new session if necessary,
    initiates the simulation, monitors its progress, and sets alpha properties
    upon completion.

    Args:
        s (SingleSession): An authenticated session object.
        simulate_data (dict): A dictionary containing the simulation parameters for the alpha.
            This should include all necessary information such as alpha type, settings, and expressions.

    Returns:
        dict: A dictionary containing:
            - 'alpha_id' (str): The ID of the simulated alpha if successful, None otherwise.
            - 'simulate_data' (dict): The original simulation data provided.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API requests.
    """

    with _simulation_slot(s):
        s = check_session_and_relogin(s)
        simulate_response = start_simulation(s, simulate_data)
        simulation_result = simulation_progress(s, simulate_response)

    if not simulation_result["completed"]:
        return {"alpha_id": None, "simulate_data": simulate_data}
    return {
        "alpha_id": simulation_result["result"]["id"],
        "simulate_data": simulate_data,
    }


def simulate_alpha_list(
    s: SingleSession,
    alpha_list: list,
    limit_of_concurrent_simulations: int = 3,
    simulation_config: dict = DEFAULT_CONFIG,
    progress_callback: Callable[[str, int, int], None] | None = None,
    show_progress: bool = True,
) -> list:
    """
    Simulate a list of alphas concurrently.

    Args:
        s (SingleSession): The authenticated session object.
        alpha_list (list): A list of alpha configurations to simulate.
        limit_of_concurrent_simulations (int, optional): The maximum number of concurrent simulations. Defaults to 3.
        simulation_config (dict, optional): Configuration for the simulation. Defaults to DEFAULT_CONFIG.

    Returns:
        list: A list of dictionaries containing simulation results for each alpha.

    Raises:
        requests.exceptions.RequestException: If there's an error during the simulation process.
    """
    if (limit_of_concurrent_simulations < 1) or (limit_of_concurrent_simulations > 8):
        logger.warning("Limit of concurrent simulation should be 1..8, will be set to 3")
        limit_of_concurrent_simulations = 3

    result_list = []

    with ThreadPool(limit_of_concurrent_simulations) as pool:
        with tqdm.tqdm(
            total=len(alpha_list),
            disable=not show_progress,
        ) as pbar:
            simulations_completed = 0
            for result in pool.imap_unordered(partial(simulate_single_alpha, s), alpha_list):
                result_list.append(result)
                pbar.update()
                simulations_completed += 1
                if progress_callback:
                    progress_callback(
                        "simulation",
                        simulations_completed,
                        len(alpha_list),
                    )

    stats_list_result = []

    def func(x):
        return get_specified_alpha_stats(s, x["alpha_id"], x["simulate_data"], **simulation_config)

    with ThreadPool(3) as pool:
        statistics_completed = 0
        for result in pool.imap_unordered(func, result_list):
            stats_list_result.append(result)
            statistics_completed += 1
            if progress_callback:
                progress_callback(
                    "statistics",
                    statistics_completed,
                    len(result_list),
                )

    return _delete_duplicates_from_result(stats_list_result)


def simulate_alpha_list_multi(
    s: SingleSession,
    alpha_list: list,
    limit_of_concurrent_simulations: int = 3,
    limit_of_multi_simulations: int = 10,
    simulation_config: dict = DEFAULT_CONFIG,
    progress_callback: Callable[[str, int, int], None] | None = None,
    show_progress: bool = True,
) -> list:
    """
    Simulate a list of alphas using multi-simulation when possible.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_list (list): A list of alpha configurations to simulate.
        limit_of_concurrent_simulations (int, optional): The maximum number of concurrent simulation batches. Defaults to 3.
        limit_of_multi_simulations (int, optional): The maximum number of alphas in a multi-simulation. Defaults to 3.
        simulation_config (dict, optional): Configuration for the simulation. Defaults to DEFAULT_CONFIG.

    Returns:
        list: A list of dictionaries containing simulation results for each alpha.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API requests.
    """
    # 1 is allowed: each alpha is then sent on its own (simulate_multi_alpha
    # falls back to a single simulation), for regions that refuse batches.
    if (limit_of_multi_simulations < 1) or (limit_of_multi_simulations > 10):
        logger.warning("Limit of multi-simulation should be 2..10, will be set to 10")
        limit_of_multi_simulations = 10
    if (limit_of_concurrent_simulations < 1) or (limit_of_concurrent_simulations > 8):
        logger.warning("Limit of concurrent simulation should be 1..8, will be set to 3")
        limit_of_concurrent_simulations = 3
    if any(d["type"] == "SUPER" for d in alpha_list):
        logger.warning("Multi-Simulation is not supported for SuperAlphas, single concurrent simulations will be used")
        return simulate_alpha_list(
            s,
            alpha_list,
            limit_of_concurrent_simulations=3,
            simulation_config=simulation_config,
            progress_callback=progress_callback,
            show_progress=show_progress,
        )

    tasks = [
        alpha_list[i : i + limit_of_multi_simulations] for i in range(0, len(alpha_list), limit_of_multi_simulations)
    ]
    result_list = []

    with ThreadPool(limit_of_concurrent_simulations) as pool:
        with tqdm.tqdm(total=len(tasks), disable=not show_progress) as pbar:
            simulations_completed = 0
            for result in pool.imap_unordered(partial(simulate_multi_alpha, s), tasks):
                result_list.append(result)
                pbar.update()
                simulations_completed += len(result)
                if progress_callback:
                    progress_callback(
                        "simulation",
                        min(simulations_completed, len(alpha_list)),
                        len(alpha_list),
                    )
    result_list_flat = [item for sublist in result_list for item in sublist]

    stats_list_result = []

    def func(x):
        return get_specified_alpha_stats(s, x["alpha_id"], x["simulate_data"], **simulation_config)

    with ThreadPool(3) as pool:
        statistics_completed = 0
        for result in pool.imap_unordered(func, result_list_flat):
            stats_list_result.append(result)
            statistics_completed += 1
            if progress_callback:
                progress_callback(
                    "statistics",
                    statistics_completed,
                    len(result_list_flat),
                )

    return _delete_duplicates_from_result(stats_list_result)


def _delete_duplicates_from_result(result: list) -> list:
    """
    Remove duplicate alpha results from the simulation output.

    Args:
        result (list): A list of dictionaries containing simulation results.

    Returns:
        list: A deduplicated list of simulation results.
    """
    alpha_id_lst = []
    result_new = []
    for x in result:
        if x["alpha_id"] is not None:
            if x["alpha_id"] not in alpha_id_lst:
                result_new.append(x)
                alpha_id_lst.append(x["alpha_id"])
        else:
            result_new.append(x)
    return result_new


def set_alpha_properties(
    s: SingleSession,
    alpha_id: str,
    name: Union[str, object] = _UNSET,
    color: Union[str, object] = _UNSET,
    category: Union[Category, object] = _UNSET,
    regular_desc: Union[str, object] = _UNSET,
    selection_desc: Union[str, object] = _UNSET,
    combo_desc: Union[str, object] = _UNSET,
    osmosis_points: Union[int, object] = _UNSET,
    tags: Union[list[str], object] = _UNSET,
) -> requests.Response:
    """
    Update the properties of an alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha to update.
        name (str, optional): The new name for the alpha. If not ptovided - is not changed.
            If set to None - description is removed.
        color (str, optional): The new color for the alpha. If not ptovided - is not changed.
            If set to None - color is removed.
        category (str, optional): Alpha category. If not ptovided - is not changed.
            If set to None - category is removed.
        regular_desc (str, optional): Description for regular alpha. If not ptovided - is not changed.
            If set to None - description is removed.
        selection_desc (str, optional): Description for the selection part of a super alpha. If not ptovided - is not changed.
        combo_desc (str, optional): Description for the combo part of a super alpha. If not ptovided - is not changed.
        osmosis_points (int, optional): Osmosis points, int from 1 to 100_000. If not ptovided - is not changed.
            If set to None - points are removed.
        tags (list, optional): List of tags to apply to the alpha. If not ptovided - is not changed.
            If set to empty list - [] tags are removed.

    Returns:
        requests.Response: The response object from the API call.
    """

    if osmosis_points is not _UNSET and osmosis_points is not None:
        if not isinstance(osmosis_points, int):
            raise TypeError(f"osmosis_points must be int or None, got {type(osmosis_points)!r}")
        if not (1 <= osmosis_points <= 100_000):
            raise ValueError(f"osmosis_points must be between 1 and 100000, got {osmosis_points}")
    option_map = {
        "name": name,
        "color": color,
        "category": category,
        "tags": tags,
        "osmosisPoints": osmosis_points,
        "regular": {"description": regular_desc} if regular_desc is not _UNSET else _UNSET,
        "selection": {"description": selection_desc} if selection_desc is not _UNSET else _UNSET,
        "combo": {"description": combo_desc} if combo_desc is not _UNSET else _UNSET,
    }
    params = {k: v for k, v in option_map.items() if v is not _UNSET}
    response = s.patch(brain_api_url + "/alphas/" + alpha_id, json=params)

    return response


def _get_alpha_pnl(
    s: SingleSession,
    alpha_id: str,
    pnl_type: str = "pnl",
) -> pd.DataFrame:
    """
    Retrieve the PnL data for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.
        pnl_type (str): 'pnl' to get cumulative pnl, 'daily-pnl' to get daily pnl.

    Returns:
        pandas.DataFrame: A DataFrame containing the PnL data for the alpha.
    """

    while True:
        result = s.get(brain_api_url + "/alphas/" + alpha_id + f"/recordsets/{pnl_type}")
        if "retry-after" in result.headers:
            time.sleep(float(result.headers["Retry-After"]))
        else:
            break
    pnl = result.json()
    if pnl.get("records", 0) == 0:
        return pd.DataFrame()
    columns = [dct["name"] for dct in pnl["schema"]["properties"]]
    pnl_df = (
        pd.DataFrame(pnl["records"], columns=columns)
        .assign(alpha_id=alpha_id, date=lambda x: pd.to_datetime(x.date, format="%Y-%m-%d"))
        .set_index("date")
    )
    return pnl_df


def get_alpha_pnl(s: SingleSession, alpha_id: str) -> pd.DataFrame:
    """
    Retrieve the cumulative PnL data for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        pandas.DataFrame: A DataFrame containing the PnL data for the alpha.
    """

    return _get_alpha_pnl(s, alpha_id, "pnl")


def get_alpha_yearly_stats(s: SingleSession, alpha_id: str) -> pd.DataFrame:
    """
    Retrieve the yearly statistics for a specific alpha.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.

    Returns:
        pandas.DataFrame: A DataFrame containing the yearly statistics for the alpha.
    """

    while True:
        result = s.get(brain_api_url + "/alphas/" + alpha_id + "/recordsets/yearly-stats")
        if "retry-after" in result.headers:
            time.sleep(float(result.headers["Retry-After"]))
        else:
            break
    stats = result.json()

    if stats.get("records", 0) == 0:
        return pd.DataFrame()
    columns = [dct["name"] for dct in stats["schema"]["properties"]]
    yearly_stats_df = pd.DataFrame(stats["records"], columns=columns).assign(alpha_id=alpha_id)
    return yearly_stats_df


def _check_rate_limit(response: requests.Response) -> None:
    """Sleep based on rate-limit headers."""

    header_keys = {
        "limit_minute": "x-ratelimit-limit-minute",
        "remaining_minute": "x-ratelimit-remaining-minute",
        "limit_second": "x-ratelimit-limit-second",
        "remaining_second": "x-ratelimit-remaining-second",
    }
    parsed = {}
    for key, header_name in header_keys.items():
        val = response.headers.get(header_name)
        if val is None:
            logger.warning(f"Failed to parse rate-limit values: missing header {header_name}")
            return
        try:
            parsed[key] = int(val)
        except (ValueError, TypeError):
            parsed[key] = 30
            logger.warning(f"Failed to parse rate-limit values: cannot convert {header_name}={val} to int")
            return
    logger.debug(
        f"""
        Rate limit:
        remaining_minute={parsed["remaining_minute"]},
        limit_minute={parsed["limit_minute"]};
        remaining_second={parsed["remaining_second"]},
        limit_second={parsed["limit_second"]}
        """
    )
    if parsed["remaining_second"] < 1:
        logger.debug(f"Status code: {response.status_code}, sleep 1 sec")
        time.sleep(1)
    if parsed["remaining_minute"] <= 1:
        logger.info(f"Rate limit {parsed["limit_minute"]} reached (per minute). Sleeping for a minute...")
        time.sleep(60)


def get_datasets(
    s: SingleSession,
    instrument_type: str = "EQUITY",
    region: str = "USA",
    delay: int = 1,
    universe: str = "TOP3000",
    theme: Optional[bool] = None,
) -> pd.DataFrame:
    """
    Retrieve available datasets based on specified parameters.

    Args:
        s (SingleSession): An authenticated session object.
        instrument_type (str, optional): The type of instrument. Defaults to "EQUITY".
        region (str, optional): The region. Defaults to "USA".
        delay (int, optional): The delay. Defaults to 1.
        universe (str, optional): The universe. Defaults to "TOP3000".
        theme (bool | None, optional):
            - True  -> return only datasets that are in a theme
            - False -> return only datasets that are not in a theme
            - None  -> ignore theme filter (all datasets)
          Defaults to None.

    Returns:
        pandas.DataFrame: A DataFrame containing information about available datasets.
    """
    url = (
        brain_api_url
        + "/data-sets?"
        + f"instrumentType={instrument_type}&region={region}&delay={delay}&universe={universe}"
    )
    if theme is not None:
        theme_str = "true" if theme else "false"
        url += f"&theme={theme_str}"
    result = s.get(url)
    _check_rate_limit(result)
    datasets_df = pd.DataFrame(result.json()["results"])
    datasets_df = expand_dict_columns(datasets_df)
    return datasets_df


def get_datafields(
    s: SingleSession,
    instrument_type: str = "EQUITY",
    region: str = "USA",
    delay: int = 1,
    universe: str = "TOP3000",
    search: str = "",
    dataset_id: Optional[str] = None,
    page_size: int = 50,
) -> pd.DataFrame:
    """
    Retrieve available datafields based on specified parameters.

    Args:
        s (SingleSession): An authenticated session object.
        instrument_type (str, optional): The type of instrument. Defaults to "EQUITY".
        region (str): The region. Defaults to "USA".
        delay (int): The delay. Defaults to 1.
        universe (str): The universe. Defaults to "TOP3000".
        search (str, optional): A search string to filter datafields. Defaults to "".
        dataset_id (str, optional): Limit results to one dataset ID. Defaults to None.
        page_size (int, optional): API page size used while retrieving all results.
            Defaults to 50.

    Returns:
        pandas.DataFrame: A DataFrame containing information about available datafields.
    """

    if page_size < 1 or page_size > 100:
        raise ValueError("page_size must be between 1 and 100")

    params: dict[str, Union[str, int]] = {
        "instrumentType": instrument_type,
        "region": region,
        "delay": delay,
        "universe": universe,
        "limit": page_size,
    }
    if search:
        params["search"] = search
    if dataset_id:
        params["dataset.id"] = dataset_id

    logger.info(
        "Getting fields for dataset=%s, region=%s, delay=%s, universe=%s, search=%s",
        dataset_id or "ALL",
        region,
        delay,
        universe,
        search or "NONE",
    )

    datafields: list[dict] = []
    offset = 0
    while True:
        request_params = {**params, "offset": offset}
        payload = None
        result = None
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            result = s.get(
                brain_api_url + "/data-fields",
                params=request_params,
            )
            logger.debug(
                "Get datafields, status_code:%s, offset:%s, attempt:%s",
                result.status_code,
                offset,
                attempt,
            )
            result.raise_for_status()
            _check_rate_limit(result)
            try:
                candidate_payload = result.json()
            except ValueError:
                candidate_payload = None
            if isinstance(candidate_payload, dict):
                payload = candidate_payload
                break

            content_type = result.headers.get("content-type", "unknown")
            body_preview = " ".join((result.text or "").split())[:200]
            if attempt < max_attempts:
                retry_after = result.headers.get("Retry-After")
                try:
                    retry_delay = (
                        float(retry_after)
                        if retry_after is not None
                        else float(attempt)
                    )
                except (TypeError, ValueError):
                    retry_delay = float(attempt)
                logger.warning(
                    "BRAIN data-fields returned non-JSON content; retrying "
                    "dataset=%s offset=%s attempt=%s/%s status=%s "
                    "content_type=%s body=%r",
                    dataset_id or "ALL",
                    offset,
                    attempt,
                    max_attempts,
                    result.status_code,
                    content_type,
                    body_preview or "<empty>",
                )
                time.sleep(max(0.0, min(retry_delay, 30.0)))
                continue

            raise RuntimeError(
                "BRAIN data-fields returned an empty or non-JSON response "
                f"after {max_attempts} attempts "
                f"(dataset={dataset_id or 'ALL'}, offset={offset}, "
                f"status={result.status_code}, content_type={content_type}, "
                f"body={body_preview or '<empty>'!r}). "
                "Retry the research run; if this persists, refresh the BRAIN "
                "session and check API availability."
            )

        if payload is None:
            raise RuntimeError(
                "BRAIN data-fields response could not be decoded"
            )
        page = payload.get("results", [])
        if not isinstance(page, list):
            raise ValueError("BRAIN data-fields response contains invalid results")
        datafields.extend(page)

        total_count = payload.get("count")
        offset += len(page)
        if not page:
            break
        if isinstance(total_count, int) and offset >= total_count:
            break
        if len(page) < page_size:
            break

    datafields_df = pd.DataFrame(datafields)
    if datafields_df.empty:
        return datafields_df
    return expand_dict_columns(datafields_df)


def get_operators(s: SingleSession) -> pd.DataFrame:
    """
    Fetches and processes the list of operators from the WorldQuant Brain API.

    This function retrieves the operators from the provided session `s`,
    explodes the 'scope' column (which contains lists) into separate rows,
    and returns the resulting DataFrame.

    Args:
    s (SingleSession): An authenticated session object.

    Returns:
    pd.DataFrame: A DataFrame containing the operators with each scope entry
    as a separate row.
    """
    df = pd.DataFrame(s.get(brain_api_url + "/operators").json())
    return df.explode('scope').reset_index(drop=True)


def get_simulation_setting_schema(s: SingleSession) -> dict:
    """Return the account-visible BRAIN simulation settings schema."""

    response = s.options(brain_api_url + "/simulations")
    response.raise_for_status()
    payload = response.json()
    return payload["actions"]["POST"]["settings"]["children"]


def get_instrument_type_region_delay(
    s: SingleSession,
    settings_options: Optional[dict] = None,
) -> pd.DataFrame:
    """
    Retrieves and organizes instrument type, region, and delay data into a DataFrame.

    Parameters:
        s (SingleSession): The session object used for making the API call.

    Returns:
        df (pd.DataFrame): A DataFrame containing the instrument type, region, delay, universe, and neutralization data.

    The function fetches the settings options from the simulations endpoint and extracts the 'Instrument type',
    'Region', 'Universe', 'Delay', and 'Neutralization' data. It then organizes this data into a list of dictionaries,
    each containing the instrument type, region, delay, universe, and neutralization for a particular combination
    of instrument type, region, and delay. This list is then converted into a DataFrame and returned.
    """

    settings_options = (
        settings_options
        if settings_options is not None
        else get_simulation_setting_schema(s)
    )
    data = [
        {settings_options[key]['label']: settings_options[key]['choices']}
        for key in settings_options.keys()
        if settings_options[key].get('type') == 'choice'
        and 'label' in settings_options[key]
        and 'choices' in settings_options[key]
    ]

    instrument_type_data = {}
    region_data = {}
    universe_data = {}
    delay_data = {}
    neutralization_data = {}

    for item in data:
        if 'Instrument type' in item:
            instrument_type_data = item['Instrument type']
        elif 'Region' in item:
            region_data = item['Region']['instrumentType']
        elif 'Universe' in item:
            universe_data = item['Universe']['instrumentType']
        elif 'Delay' in item:
            delay_data = item['Delay']['instrumentType']
        elif 'Neutralization' in item:
            neutralization_data = item['Neutralization']['instrumentType']

    data_list = []

    for instrument_type in instrument_type_data:
        for region in region_data[instrument_type['value']]:
            for delay in delay_data[instrument_type['value']]['region'][region['value']]:
                row = {'InstrumentType': instrument_type['value'], 'Region': region['value'], 'Delay': delay['value']}
                row['Universe'] = [
                    item['value'] for item in universe_data[instrument_type['value']]['region'][region['value']]
                ]
                row['Neutralization'] = [
                    item['value'] for item in neutralization_data[instrument_type['value']]['region'][region['value']]
                ]
                data_list.append(row)

    df = (
        pd.DataFrame(data_list)
        .sort_values(
            by=['InstrumentType', 'Region', 'Delay'],
            ascending=False,
        )
        .reset_index(drop=True)
    )
    return df


def performance_comparison(
    s: SingleSession, alpha_id: str, team_id: Optional[str] = None, competition: Optional[str] = None
) -> dict:
    """
    Retrieve performance comparison data for merged performance check.

    Args:
        s (SingleSession): An authenticated session object.
        alpha_id (str): The ID of the alpha.
        team_id (str, optional): The ID of the team for comparison. Defaults to None.
        competition (str, optional): The ID of the competition for comparison. Defaults to None.

    Returns:
        dict: A dictionary containing the performance comparison data.

    Raises:
        requests.exceptions.RequestException: If there's an error in the API request.
    """
    if competition is not None:
        part_url = f"competitions/{competition}"
    elif team_id is not None:
        part_url = f"teams/{team_id}"
    else:
        part_url = "users/self"
    while True:
        result = s.get(brain_api_url + f"/{part_url}/alphas/" + alpha_id + "/before-and-after-performance")
        if "retry-after" in result.headers:
            time.sleep(float(result.headers["Retry-After"]))
        else:
            break
    if result.json().get("stats", 0) == 0:
        logger.warning(f"Cant get performance comparison for alpha_id {alpha_id}. {result.json()}")
        return {}
    if result.status_code != 200:
        logger.warning(f"Cant get performance comparison for alpha_id {alpha_id}. {result.json()}")
        return {}

    return result.json()
