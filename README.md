# Alpha Creation Engine

This project will host all code related to the Alpha Creation Engine

**Installation Instructions**

We recommend using one of the following IDEs for coding and analysis in Python.
Both IDEs will install the underlying Python language requirements and the most commonly used packages along with it. For specific requirements refer to requirements.txt

Anaconda (Jupyter Notebook) -
Anaconda installs multiple IDEs including Jupyter Notebooks.
You can download Anaconda for your respective machine from https://www.anaconda.com/download#downloads

To know how to launch your first jupyter notebook, you can follow this link - https://docs.anaconda.com/free/anaconda/getting-started/hello-world/#run-python-in-a-jupyter-notebook

For a more detailed installation guide 

    Windows users - https://docs.anaconda.com/free/anaconda/install/windows/
    MacOS users - https://docs.anaconda.com/free/anaconda/install/mac-os/
    Linux users - https://docs.anaconda.com/free/anaconda/install/linux/

PyCharm -
PyCharm is another strong IDE that can help you create your machine alpha Python scripts.
A detailed installation guide - https://www.jetbrains.com/help/pycharm/installation-guide.html

    For Windows users - https://www.jetbrains.com/pycharm/download/#section=windows
    For MacOS users - https://www.jetbrains.com/pycharm/download/#section=mac
    For Linux users - https://www.jetbrains.com/pycharm/download/#section=linux

Apart from the IDEs you might need some specific packages which we have recommended in the requirements.txt file
A simple 'pip install -r requirements.txt' in the command line will install these packages for you.

## Telegram authentication notifications

`telegram_bot.py` provides the Telegram component for unattended BRAIN
automation. It sends biometric-authentication links only to one configured
chat and can wait for a matching one-time `/auth_done` command.

1. Create a Telegram bot with `@BotFather`.
2. Copy `.env.example` to your preferred local secrets file and provide
   `TELEGRAM_BOT_TOKEN` and the numeric `TELEGRAM_CHAT_ID`. Do not commit the
   real token.
3. Export those variables into the shell that runs the automation.
4. Validate the configuration:

       python telegram_bot.py check

5. Send a test message:

       python telegram_bot.py send "WorldQuant BRAIN bot is ready"

6. Test the authentication-link flow:

       python telegram_bot.py send-auth-link "https://example.com/auth" --wait

The final command sends a one-time confirmation command to the configured
chat. Complete authentication, then copy or tap the displayed
`/auth_done <request-id>` command. Only the configured chat can confirm it.

The bot uses Telegram long polling while waiting for confirmation. Do not run
another `getUpdates` consumer for the same bot token at the same time.

When `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` are exported, ACE automatically
uses Telegram for BRAIN Persona/biometric challenges. Any script can continue
to call:

    session = ace.start_session()

If the saved BRAIN session is expired, ACE signs in with the configured BRAIN
credentials, sends the new Persona URL to Telegram, and polls BRAIN until
verification completes. No `/auth_done` reply or terminal input is required.
ACE sends a success message and saves the refreshed session automatically.

The default verification timeout is 10 minutes with polling every 5 seconds.
These may be changed with `BRAIN_PERSONA_AUTH_TIMEOUT_SECONDS` and
`BRAIN_PERSONA_POLL_SECONDS`.

## Generate an LLM operator reference

Fetch the operators enabled for your BRAIN account and render their API
signatures, scopes, descriptions, access levels, and intended use as Markdown:

    python generate_operator_reference.py

ACE will read the usual BRAIN credential environment variables or prompt for
credentials locally. The default output is `brain_operators_reference.md`.
Choose another path with:

    python generate_operator_reference.py --output docs/operators.md

## Reuse BRAIN sessions across scripts

`ace.start_session()` now saves the authenticated BRAIN cookies to
`~/secrets/platform-brain-session.json`. Every ACE script that calls
`start_session()` first loads and validates that file, so credentials and
biometric verification are requested only when the saved session has expired
or has less than 60 seconds remaining.

The session file is written atomically with owner-only `0600` permissions, and
the containing secrets directory is restricted to `0700`. It is equivalent to
a temporary credential: never commit, share, or upload it.

To choose another location, use a real writable path (this is optional):

    export BRAIN_SESSION_FILE="$HOME/.ace/platform-brain-session.json"

To deliberately force a new login:

    python -c "import ace_lib as ace; ace.start_session(force_relogin=True)"

## Cache dataset fields as Markdown

Fetch and document every field returned for a dataset and a specific BRAIN
configuration:

    python dataset_fields.py news18

The default configuration is `EQUITY / USA / TOP3000 / Delay 1`. Customize it
when needed:

    python dataset_fields.py analyst4 \
        --region GLB \
        --universe MINVOL1M \
        --delay 1

Before contacting BRAIN, the helper checks its local index and the `fields`
folder. Cached files are organized as:

    fields/<category>/<dataset-name>--<dataset-id>/<configuration>.md

Each Markdown file contains the dataset description and metrics plus individual
field descriptions, types, region, universe, delay, user count, generated-alpha
count, coverage, and value score whenever BRAIN provides them.

Refresh changing descriptions and metrics explicitly:

    python dataset_fields.py news18 --force

## Hypothesis-first alpha orchestrator

The orchestrator separates LLM research judgment from deterministic BRAIN
validation:

Start with `docs/ACE_RESEARCH_WORKFLOW.md` for a plain-language system overview,
the complete user workflow, and the operating contract for future AI agents.

    hypothesis -> catalog grounding -> typed expression tree -> compiler
        -> simulation budget -> BRAIN -> evaluator -> persistence

The LLM can search datasets, fields, and operators, but it cannot access raw
HTTP, credentials, Telegram tokens, Supabase keys, arbitrary SQL, or alpha
submission. Expressions are returned as typed trees and compiled only after
field availability, VECTOR handling, operator scope, argument count, expression
depth, and candidate budgets pass.

Run, hypothesis, and candidate identities are code-owned UUIDs. Provider-made
placeholder IDs are replaced and candidate lineage is relinked before any
Supabase write.

### Configuration

Copy `.env.example` to `.env` and set values locally. The CLI reads `.env`
without executing it as a shell script. For the official OpenAI API, manager
planning requires:

    OPENAI_API_KEY=...
    ALPHA_AGENT_MODEL=gpt-5-mini

The planner constructs an OpenAI SDK client explicitly. An OpenAI-compatible
provider can use a different endpoint:

    ALPHA_AGENT_API_KEY=...
    ALPHA_AGENT_BASE_URL=https://provider.example/v1
    ALPHA_AGENT_MODEL=provider-model
    ALPHA_AGENT_API_MODE=chat_completions

`ALPHA_AGENT_*` takes precedence over `OPENAI_*`. A custom URL defaults to the
Chat Completions adapter; the official OpenAI default uses the Responses API.
The alternate provider must support OpenAI-compatible tool calls. Custom URLs
default to typed proposal submission through a function tool, so they do not
require `response_format` support. Set
`ALPHA_AGENT_STRUCTURED_OUTPUTS=true` only when the provider implements
JSON-schema response formats. Custom-provider tracing defaults off.
For providers that expose a `thinking.type` request field, set
`ALPHA_AGENT_THINKING=enabled` or `ALPHA_AGENT_THINKING=disabled`. The planner
passes the selection on every model call as
`extra_body={"thinking": {"type": "..."}}`; leave it unset to omit the field.
`ALPHA_AGENT_MAX_OUTPUT_TOKENS` controls the generation budget; DeepSeek
endpoints default to `8192` to prevent long proposals from being truncated.
The tool-free finalizer also defaults to DeepSeek JSON-object mode. Override
this with `ALPHA_AGENT_JSON_OUTPUT=true` or `false` for other compatible
Chat Completions providers.

Research-memory embeddings are generated by the private Supabase
`research-embed` Edge Function using its built-in `gte-small` model:

    RESEARCH_EMBEDDINGS_ENABLED=true
    RESEARCH_EMBEDDING_FUNCTION=research-embed

Set `RESEARCH_EMBEDDINGS_ENABLED=false` to use indexed keyword retrieval only.

Online dataset expansion and simulation use the existing ACE session and
Telegram authentication settings. Supabase is optional; without it, every
event is appended to `research_runs/events.jsonl`.

To enable Supabase, apply `supabase_schema.sql`, then
`supabase_research_memory.sql`, `supabase_simulation_settings.sql`, and
`supabase_progress_notifications.sql`, followed by
`supabase_progress_counter_fix.sql` and
`supabase_storage_optimization.sql`, `supabase_native_embeddings.sql`, and
`supabase_campaigns.sql`:

    SUPABASE_URL=...
    SUPABASE_SERVICE_ROLE_KEY=...

The service-role key must remain only in the trusted local process.

If a campaign reports PostgREST error `PGRST205` for
`public.research_campaigns`, the campaign migration has not been applied to
that Supabase project. Open the Supabase SQL Editor, run the complete
`supabase_campaigns.sql` file, and retry. The migration is idempotent and
reloads the PostgREST schema cache when it finishes.

The final migrations add permanent, retry-safe counters for simulation
attempts and unique alpha IDs. They also store the last successfully delivered
Telegram checkpoint. Simulation attempts are keyed by candidate identity,
while generated alphas are keyed by BRAIN alpha ID, so a repeated simulation
can increase the attempt total without inflating the unique-alpha total.

Progress notifications are enabled automatically when Telegram is configured.
The first persisted simulation sends immediately. Later updates send after ten
new simulations or after one hour when at least one new simulation exists.
Override the cadence locally:

    ALPHA_PROGRESS_TELEGRAM_ENABLED=true
    ALPHA_PROGRESS_NOTIFY_EVERY_SIMULATIONS=10
    ALPHA_PROGRESS_NOTIFY_MIN_INTERVAL_SECONDS=3600

Inspect the permanent totals or force an immediate Telegram update:

    python run_alpha_research.py progress
    python run_alpha_research.py progress --notify

Active research workflows also show a terminal spinner/progress bar and send
Telegram messages when the workflow starts, every 30 minutes while hypothesis
planning or simulation is still active, and when it completes or fails:

```text
ALPHA_RUN_PROGRESS_TERMINAL_ENABLED=true
ALPHA_RUN_PROGRESS_TELEGRAM_ENABLED=true
ALPHA_RUN_PROGRESS_INTERVAL_SECONDS=1800
```

Simulation progress covers both BRAIN execution and the subsequent statistics
and correlation retrieval stage. When the live terminal renderer is active,
the lower-level ACE `tqdm` bar is disabled to avoid overlapping displays.

### Storage-efficient raw results

Postgres retains the fields needed for filtering and research: headline
metrics, normalized BRAIN checks, yearly metrics, evaluations, taxonomy,
research memory, and archive integrity metadata. The complete
`SimulationOutcome` is serialized once, gzip-compressed, and stored in the
private `research-raw-results` Supabase Storage bucket. If Storage cannot be
reached, the trusted runner writes a permission-restricted local archive under
`research_runs/raw/`.

This removes duplicated check lists and train/test/raw sections from new
simulation rows. On the completed smoke test, logical Postgres usage fell from
24.45 KiB to 16.93 KiB while the complete 9.3 KB outcome remained available in
a verified 1.98 KB gzip archive.

Optional archive configuration:

    RESEARCH_RAW_ARCHIVE_BUCKET=research-raw-results
    RESEARCH_RAW_ARCHIVE_DIR=research_runs/raw

The research-memory migration adds a controlled multi-label taxonomy
(`asset_class`, `research_domain`, `mechanism`, and `catalyst`), exact
full-text retrieval, optional 384-dimensional Supabase semantic retrieval, and
hypothesis/area scorecards. The planner receives only narrow search and
scorecard tools plus the fixed post-action review; it never receives arbitrary
files, SQL, or the service-role key.

Every hypothesis is classified before simulation and includes a novelty
statement derived from prior research. Area scorecards use hypotheses—not
candidate variants—as the primary unit, and report sample confidence,
smoothed acceptance, simulations consumed, performance, stability, failed
checks, field popularity, viability, and correlation-based crowding.

Simulation settings are also researched rather than blindly swept. For an
online run, the planner pulls the connected account's complete simulation
setting schema: valid instrument/region/delay/universe contexts, contextual
neutralizations, choice values, and numeric limits. It can select the
hypothesis-fit context and queries datasets and fields in that selected context.
It combines those hard account constraints with setting scorecards for the
hypothesis's domain or mechanism to choose decay, truncation, neutralization,
pasteurization, NaN handling, and max trade. It records an evidence-labelled
baseline and may propose at most two alternatives. Each alternative must change
exactly one tunable setting and reuse the identical baseline expression.

Every recommended profile is checked again before persistence or simulation.
If the BRAIN settings endpoint is unavailable, the planner safely retains the
CLI structural context instead of inventing another region or universe. In a
campaign, the selected structural context is fixed after round one so later
rounds compare implementations consistently while tunable settings may continue
to improve through controlled tests.

The planner also reads `docs/POST_ACTION_REVIEW.md` before proposing a
hypothesis. This living review records recurring research pitfalls, corrective
actions, completed-run lessons, and a reusable review template. Semantic
retrieval is used to discover conceptual overlap; actual crowding is assessed
separately with shared-field evidence and self/production correlation.

Inspect the memory directly:

    python run_alpha_research.py memory-search \
        "earnings surprise followed by slow information diffusion"

Backfill missing Supabase-native embeddings:

    python run_alpha_research.py embeddings-backfill

    python run_alpha_research.py area-scorecards \
        --dimension research_domain

    python run_alpha_research.py settings-scorecards \
        --context-dimension research_domain \
        --context-term earnings \
        --setting-dimension neutralization

### Inspect and search catalogs

    python run_alpha_research.py inspect-catalog

    python run_alpha_research.py search fields "negative news sentiment"

    python run_alpha_research.py search operators "rolling zscore"

### Plan without contacting BRAIN

This uses the manager LLM and only cached BRAIN catalogs:

    python run_alpha_research.py research \
        "Test whether unusually negative company news overreacts and reverses" \
        --offline

The report is written beneath `research_runs/<run-id>/report.json`. A planning
run compiles and validates candidates but does not simulate or submit them.
Reports are written for both successful and failed terminal states. A failure
report contains the exception type, failure phase, run error, planner
diagnostics, and any proposal, compiled candidates, simulations, or evaluations
completed before the failure. Supplying `--output PATH` uses that path for
either outcome. Report writes are atomic.

### Let the LLM originate the research statement

No research idea is required:

    python run_alpha_research.py discover --offline

The planner reviews the post-action lessons, research-area scorecards, prior
research, crowding evidence, simulation-setting evidence, and the available
catalog. It then chooses one economically plausible, falsifiable research
statement and builds grounded candidates. The generated hypothesis title is
stored as the run's research idea. Omit `--offline` to allow live catalog
expansion, or add `--simulate` to explicitly authorize BRAIN simulation:

    python run_alpha_research.py discover --simulate --max-candidates 8

Autonomous discovery does not submit alphas and does not run continuously; each
command creates exactly one bounded research proposal.

Planning is protected by separate exploration, finalization, and wall-clock
budgets. The application preloads lessons, account settings, area scorecards,
and semantic prior-research results before the model starts. Repeated tool
requests are cached, and dataset, field, vector-memory, setting-scorecard, and
operator lookups have configurable quotas. The defaults allow 16 exploration
turns, two tool-free finalization attempts, and 15 minutes total. Configure
these with the `ALPHA_AGENT_*` planner variables in `.env.example`. Successful
run reports include `planning_diagnostics`, and the same summary is persisted
as a `planner.completed` run event.

### Iteratively improve one hypothesis

The campaign command keeps the economic thesis, direction, taxonomy, horizon,
and falsification conditions fixed while generating new implementation
families from measured results:

```powershell
python run_alpha_research.py campaign `
    "Test whether unusually negative company news overreacts and reverses" `
    --simulate `
    --batch-size 8 `
    --max-rounds 5 `
    --max-total-simulations 40 `
    --stop-after-stalled-rounds 2
```

To let the planner discover the root hypothesis before starting the same
iterative workflow, omit the idea and use:

```powershell
python run_alpha_research.py campaign-discover `
    --simulate `
    --batch-size 8 `
    --max-rounds 5 `
    --max-total-simulations 40 `
    --stop-after-stalled-rounds 2
```

The discovered hypothesis title becomes the campaign idea and is persisted in
the campaign report. Later rounds keep that thesis fixed while learning from
the measured outcomes exactly as an idea-driven campaign does.

Each later candidate records its iteration, variation type, rationale, and
parent candidate. Previously compiled expression hashes are rejected across
the campaign. If a candidate produces Sharpe below `-1.25`, the next round
deterministically tests `reverse(<parent expression>)` with the parent's
settings unchanged, then continues controlled refinement from that child. A
previously reversed expression is unwrapped instead of double-negated.

The loop stops when an accepted candidate has completed the configured
confirmation rounds, improvement stalls, or a round/simulation budget is
exhausted. One additional controlled confirmation round is the default; set
`--confirmation-rounds 0` to stop on the first accepted round.

If a campaign round exhausts its planning budget, the campaign retries that
round once with half the candidate batch and reuses the captured evidence. If
the retry also fails, only that round is skipped; completed rounds and their
simulations remain intact. The campaign report records each skipped planning
round under `planning_failures`, and terminal/Telegram progress identifies the
recovery or skip.

The complete campaign report is written beneath
`research_runs/campaigns/<campaign-id>/campaign.json`. Campaigns still never
submit alphas automatically. Failed campaigns write the same file with status
`FAILED`, failure metadata, completed rounds, and any partial failing round.
The top-level `current_iteration` records the most recent attempted round;
`campaign.rounds_completed` separately records the latest completed round.

### Plan with live catalog expansion

Omit `--offline`. ACE reuses the saved session and sends a Persona link through
Telegram only if authentication has expired:

    python run_alpha_research.py research \
        "Test whether changes in analyst expectations predict medium-term returns"

### Simulate explicitly

Simulation is opt-in:

    python run_alpha_research.py research \
        "Test whether unusually negative company news overreacts and reverses" \
        --simulate \
        --max-candidates 8

The default policy permits at most eight candidates, three concurrent BRAIN
batches, and ten alphas per multi-simulation. Results are evaluated against
deterministic Sharpe, fitness, turnover, BRAIN-test, self-correlation, and
production-correlation gates. Accepted means "passed research gates"; the
orchestrator intentionally has no submission tool. Submission remains a human
decision.

Set `ALPHA_MAX_CONCURRENT_SIMULATIONS` in `.env` to control concurrent BRAIN
batches. The accepted range is `1..8`; the default is `3`:

```env
ALPHA_MAX_CONCURRENT_SIMULATIONS=5
```

### Execute a reviewed proposal

You may inspect or edit a saved `ResearchProposal` JSON and execute it without
another LLM call:

    python run_alpha_research.py execute proposal.json

Add `--simulate` only after reviewing its hypothesis, fields, and expressions.

### Run the deterministic smoke test

The smoke test uses one retrieved RavenPack VECTOR field and only operators
available to the connected BRAIN account:

    python run_test_simulation.py

It compiles and simulates:

    rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))

The full result is saved to
`research_runs/test_simulation_result.json`. When `SUPABASE_URL` and
`SUPABASE_SERVICE_ROLE_KEY` are configured, future runs use the normalized
Supabase schema and native embedding function; otherwise the orchestrator retains
an append-only local JSONL audit trail.

See `docs/LLM_ALPHA_AUTHORING_GUIDE.md` for the exact hypothesis, retrieval,
typed-expression, validation, evaluation, and storage contract an LLM must
follow. The completed sample and its rejected metrics are documented in
`docs/TEST_SIMULATION_REPORT.md`. Recurring lessons and the post-run review
template live in `docs/POST_ACTION_REVIEW.md`.
