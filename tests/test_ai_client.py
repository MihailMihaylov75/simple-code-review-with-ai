
from typing import Any

import pytest

import src.ai_client as ai_client


class FakeMessage:
    def __init__(self, content: str) -> None:
        self.content = content


class FakeChoice:
    def __init__(self, content: str) -> None:
        self.message = FakeMessage(content=content)


class FakeResponse:
    def __init__(self, content: str) -> None:
        self.choices = [FakeChoice(content=content)]


class FakeChatCompletions:
    def create(self, model: str, messages: list[dict[str, Any]]) -> FakeResponse:
        """
        Fake implementation that ignores arguments and returns a predictable response.
        """
        return FakeResponse(content="Fake review: everything looks fine.")


class FakeChat:
    def __init__(self) -> None:
        self.completions = FakeChatCompletions()


class FakeClient:
    def __init__(self) -> None:
        self.chat = FakeChat()


def test_get_client_raises_without_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Asserts that get_client raises RuntimeError when OPENAI_API_KEY is not set.
    """
    # Ensure env var is not set
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    with pytest.raises(RuntimeError):
        ai_client.get_client()


def test_review_code_string_uses_fake_client(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Asserts that review_code_string uses the client returned by get_client
    and returns the expected fake response.
    """

    fake_client = FakeClient()

    # Replace ai_client.get_client with a lambda that returns our fake client.
    # Така не ни пука как е имплементирана get_client вътре.
    monkeypatch.setattr(ai_client, "get_client", lambda: fake_client)

    result = ai_client.review_code_string(
        code="print('hello')",
        language="python",
    )

    assert "Fake review:" in result
    assert "looks fine" in result
