import os
import unittest
from unittest.mock import patch

from agents import OpenAIChatCompletionsModel, OpenAIResponsesModel

from alpha_orchestrator.llm import AgentModelConfig, agent_api_key_available
from alpha_orchestrator.research_memory import SupabaseEmbeddingProvider


class AgentModelConfigTests(unittest.TestCase):
    def test_openai_defaults_to_responses_and_tracing(self):
        with patch.dict(
            os.environ,
            {"OPENAI_API_KEY": "test-key"},
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertEqual(config.model, "gpt-5-mini")
        self.assertEqual(config.api_mode, "responses")
        self.assertIsNone(config.base_url)
        self.assertTrue(config.tracing_enabled)
        self.assertTrue(config.structured_outputs_enabled)
        self.assertIsNone(config.thinking)
        self.assertIsNone(config.max_output_tokens)
        self.assertFalse(config.json_output_enabled)
        self.assertIsNone(config.build_model_settings().extra_body)
        self.assertIsInstance(config.build_model(), OpenAIResponsesModel)

    def test_custom_base_url_defaults_to_chat_completions(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_BASE_URL": "https://provider.example/v1",
                "ALPHA_AGENT_MODEL": "provider-model",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertEqual(config.model, "provider-model")
        self.assertEqual(config.api_mode, "chat_completions")
        self.assertEqual(config.base_url, "https://provider.example/v1")
        self.assertFalse(config.tracing_enabled)
        self.assertFalse(config.structured_outputs_enabled)
        self.assertIsNone(config.max_output_tokens)
        self.assertFalse(config.json_output_enabled)
        self.assertIsInstance(config.build_model(), OpenAIChatCompletionsModel)

    def test_deepseek_defaults_to_large_json_finalization(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_BASE_URL": "https://api.deepseek.com",
                "ALPHA_AGENT_MODEL": "deepseek-v4-pro",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertEqual(config.max_output_tokens, 8192)
        self.assertTrue(config.json_output_enabled)
        settings = config.build_model_settings(json_output=True)
        self.assertEqual(settings.max_tokens, 8192)
        self.assertEqual(
            settings.extra_args,
            {"response_format": {"type": "json_object"}},
        )
        finalizer_settings = config.build_finalizer_model_settings()
        self.assertEqual(
            finalizer_settings.extra_body,
            {"thinking": {"type": "disabled"}},
        )
        self.assertIsNone(finalizer_settings.extra_args)

    def test_output_controls_can_be_overridden(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_BASE_URL": "https://provider.example/v1",
                "ALPHA_AGENT_MAX_OUTPUT_TOKENS": "6000",
                "ALPHA_AGENT_JSON_OUTPUT": "true",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        settings = config.build_model_settings(json_output=True)
        self.assertEqual(settings.max_tokens, 6000)
        self.assertEqual(
            settings.extra_args,
            {"response_format": {"type": "json_object"}},
        )

    def test_invalid_max_output_tokens_is_rejected(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_MAX_OUTPUT_TOKENS": "many",
            },
            clear=True,
        ):
            with self.assertRaisesRegex(
                ValueError,
                "ALPHA_AGENT_MAX_OUTPUT_TOKENS",
            ):
                AgentModelConfig.from_env()

    def test_provider_thinking_can_be_enabled(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_THINKING": "enabled",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertEqual(config.thinking, "enabled")
        self.assertEqual(
            config.build_model_settings().extra_body,
            {"thinking": {"type": "enabled"}},
        )
        finalizer_settings = config.build_finalizer_model_settings()
        self.assertEqual(
            finalizer_settings.extra_body,
            {"thinking": {"type": "disabled"}},
        )
        self.assertIsNone(finalizer_settings.extra_args)

    def test_provider_thinking_can_be_disabled_with_boolean_alias(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_THINKING": "false",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertEqual(config.thinking, "disabled")
        self.assertEqual(
            config.build_model_settings().extra_body,
            {"thinking": {"type": "disabled"}},
        )

    def test_invalid_thinking_mode_is_rejected(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_THINKING": "sometimes",
            },
            clear=True,
        ):
            with self.assertRaisesRegex(ValueError, "ALPHA_AGENT_THINKING"):
                AgentModelConfig.from_env()

    def test_custom_provider_can_enable_native_structured_outputs(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_BASE_URL": "https://provider.example/v1",
                "ALPHA_AGENT_STRUCTURED_OUTPUTS": "true",
            },
            clear=True,
        ):
            config = AgentModelConfig.from_env()

        self.assertTrue(config.structured_outputs_enabled)

    def test_invalid_api_mode_is_rejected(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_API_KEY": "provider-key",
                "ALPHA_AGENT_API_MODE": "legacy",
            },
            clear=True,
        ):
            with self.assertRaisesRegex(ValueError, "ALPHA_AGENT_API_MODE"):
                AgentModelConfig.from_env()

    def test_agent_key_alias_is_detected(self):
        with patch.dict(
            os.environ,
            {"ALPHA_AGENT_API_KEY": "provider-key"},
            clear=True,
        ):
            self.assertTrue(agent_api_key_available())

    def test_supabase_embedding_provider_uses_edge_function(self):
        class _Functions:
            def __init__(self):
                self.calls = []

            def invoke(self, name, invoke_options=None):
                self.calls.append((name, invoke_options))
                return {
                    "model": "gte-small",
                    "dimensions": 384,
                    "embedding": [0.25] * 384,
                }

        class _Client:
            functions = _Functions()

        with patch.dict(
            os.environ,
            {"RESEARCH_EMBEDDING_FUNCTION": "research-embed"},
            clear=True,
        ):
            provider = SupabaseEmbeddingProvider.from_client(_Client())

        self.assertIsNotNone(provider)
        vector = provider.embed("research memory")
        self.assertEqual(len(vector), 384)
        self.assertEqual(
            _Client.functions.calls,
            [
                (
                    "research-embed",
                    {
                        "body": {"input": "research memory"},
                        "responseType": "json",
                    },
                )
            ],
        )


if __name__ == "__main__":
    unittest.main()
