"""OpenAI SDK configuration for OpenAI and compatible model providers."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Literal


ApiMode = Literal["responses", "chat_completions"]


def _first_env(*names: str) -> str | None:
    for name in names:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return None


def agent_api_key_available() -> bool:
    return _first_env("ALPHA_AGENT_API_KEY", "OPENAI_API_KEY") is not None


@dataclass(frozen=True)
class AgentModelConfig:
    model: str
    api_key: str
    base_url: str | None
    api_mode: ApiMode
    tracing_enabled: bool
    structured_outputs_enabled: bool

    @classmethod
    def from_env(cls, model: str | None = None) -> "AgentModelConfig":
        api_key = _first_env("ALPHA_AGENT_API_KEY", "OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "ALPHA_AGENT_API_KEY or OPENAI_API_KEY is required for planning"
            )
        base_url = _first_env("ALPHA_AGENT_BASE_URL", "OPENAI_BASE_URL")
        requested_mode = os.environ.get("ALPHA_AGENT_API_MODE", "").strip().lower()
        api_mode = requested_mode or (
            "chat_completions" if base_url else "responses"
        )
        if api_mode not in {"responses", "chat_completions"}:
            raise ValueError(
                "ALPHA_AGENT_API_MODE must be responses or chat_completions"
            )
        tracing_value = os.environ.get("ALPHA_AGENT_TRACING_ENABLED", "").lower()
        tracing_enabled = (
            tracing_value in {"1", "true", "yes", "on"}
            if tracing_value
            else base_url is None
        )
        structured_value = os.environ.get(
            "ALPHA_AGENT_STRUCTURED_OUTPUTS",
            "",
        ).lower()
        structured_outputs_enabled = (
            structured_value in {"1", "true", "yes", "on"}
            if structured_value
            else base_url is None
        )
        return cls(
            model=(
                model
                or _first_env("ALPHA_AGENT_MODEL", "OPENAI_MODEL")
                or "gpt-5-mini"
            ),
            api_key=api_key,
            base_url=base_url,
            api_mode=api_mode,  # type: ignore[arg-type]
            tracing_enabled=tracing_enabled,
            structured_outputs_enabled=structured_outputs_enabled,
        )

    def build_model(self) -> Any:
        from openai import AsyncOpenAI
        from agents import OpenAIChatCompletionsModel, OpenAIResponsesModel

        client_options: dict[str, Any] = {"api_key": self.api_key}
        if self.base_url:
            client_options["base_url"] = self.base_url
        client = AsyncOpenAI(**client_options)
        if self.api_mode == "chat_completions":
            return OpenAIChatCompletionsModel(
                model=self.model,
                openai_client=client,
            )
        return OpenAIResponsesModel(
            model=self.model,
            openai_client=client,
        )
