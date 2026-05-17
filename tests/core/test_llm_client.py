from core.llm_client import LLMClient


def test_mock_llm_returns_configured_response():
    client = LLMClient(provider="mock")
    response = client.complete([{"role": "user", "content": "hello"}])
    assert isinstance(response, str)
    assert len(response) > 0


def test_mock_llm_custom_response():
    client = LLMClient(provider="mock", mock_response="pong")
    response = client.complete([{"role": "user", "content": "ping"}])
    assert response == "pong"


def test_llm_client_defaults_to_env_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "mock")
    client = LLMClient()
    assert client.provider == "mock"
