"""OpenAI SDK configuration for OpenAI and compatible model providers."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Literal


ApiMode = Literal["responses", "chat_completions"]
ThinkingType = Literal["enabled", "disabled"]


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
    thinking: ThinkingType | None
    max_output_tokens: int | None
    json_output_enabled: bool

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
        thinking_value = (
            os.environ.get("ALPHA_AGENT_THINKING", "").strip().lower()
        )
        thinking_aliases = {
            "1": "enabled",
            "true": "enabled",
            "yes": "enabled",
            "on": "enabled",
            "0": "disabled",
            "false": "disabled",
            "no": "disabled",
            "off": "disabled",
        }
        thinking = thinking_aliases.get(thinking_value, thinking_value or None)
        if thinking not in {None, "enabled", "disabled"}:
            raise ValueError(
                "ALPHA_AGENT_THINKING must be enabled or disabled"
            )
        is_deepseek = bool(
            base_url and "deepseek.com" in base_url.lower()
        )
        max_tokens_value = os.environ.get(
            "ALPHA_AGENT_MAX_OUTPUT_TOKENS",
            "",
        ).strip()
        if max_tokens_value:
            try:
                max_output_tokens = int(max_tokens_value)
            except ValueError as exc:
                raise ValueError(
                    "ALPHA_AGENT_MAX_OUTPUT_TOKENS must be a positive integer"
                ) from exc
            if max_output_tokens <= 0:
                raise ValueError(
                    "ALPHA_AGENT_MAX_OUTPUT_TOKENS must be a positive integer"
                )
        else:
            max_output_tokens = 8192 if is_deepseek else None
        json_output_value = os.environ.get(
            "ALPHA_AGENT_JSON_OUTPUT",
            "",
        ).strip().lower()
        if json_output_value:
            if json_output_value not in thinking_aliases:
                raise ValueError(
                    "ALPHA_AGENT_JSON_OUTPUT must be true or false"
                )
            json_output_enabled = (
                thinking_aliases[json_output_value] == "enabled"
            )
        else:
            json_output_enabled = (
                is_deepseek and api_mode == "chat_completions"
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
            thinking=thinking,  # type: ignore[arg-type]
            max_output_tokens=max_output_tokens,
            json_output_enabled=json_output_enabled,
        )

    def build_model_settings(self, *, json_output: bool = False) -> Any:
        from agents import ModelSettings

        extra_body = (
            {"thinking": {"type": self.thinking}}
            if self.thinking is not None
            else None
        )
        extra_args = (
            {"response_format": {"type": "json_object"}}
            if json_output and self.json_output_enabled
            else None
        )
        return ModelSettings(
            extra_body=extra_body,
            extra_args=extra_args,
            max_tokens=self.max_output_tokens,
        )

    def build_finalizer_model_settings(self) -> Any:
        """Use a provider-neutral, tool-free mode for compact JSON recovery."""

        from agents import ModelSettings

        is_deepseek = bool(
            self.base_url and "deepseek.com" in self.base_url.lower()
        )
        extra_body = (
            {"thinking": {"type": "disabled"}}
            if self.thinking is not None or is_deepseek
            else None
        )
        return ModelSettings(
            extra_body=extra_body,
            extra_args=None,
            max_tokens=self.max_output_tokens,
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
