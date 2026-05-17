import os
from typing import Any

from dotenv import load_dotenv

load_dotenv()


class MockLLM:
    def __init__(self, response: str = "Mock LLM response."):
        self._response = response

    def complete(self, messages: list[dict], **kwargs) -> str:
        return self._response


class LLMClient:
    def __init__(
        self,
        provider: str | None = None,
        mock_response: str = "Mock LLM response.",
        model: str | None = None,
    ):
        self.provider = provider or os.getenv("LLM_PROVIDER", "anthropic")
        self.model = model or os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")
        self._mock_response = mock_response
        self._client = self._build_client()

    def _build_client(self):
        if self.provider == "mock":
            return MockLLM(self._mock_response)
        if self.provider == "anthropic":
            import anthropic
            return anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        if self.provider == "openai":
            import openai
            return openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        raise ValueError(f"Unknown provider: {self.provider}")

    def complete(
        self,
        messages: list[dict[str, Any]],
        system: str = "",
        max_tokens: int = 2048,
        **kwargs,
    ) -> str:
        if self.provider == "mock":
            return self._client.complete(messages)
        if self.provider == "anthropic":
            resp = self._client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=system,
                messages=messages,
                **kwargs,
            )
            return resp.content[0].text
        if self.provider == "openai":
            all_messages = (
                [{"role": "system", "content": system}] if system else []
            ) + messages
            resp = self._client.chat.completions.create(
                model="gpt-4o",
                messages=all_messages,
                max_tokens=max_tokens,
                **kwargs,
            )
            return resp.choices[0].message.content
