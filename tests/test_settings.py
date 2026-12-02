import pytest

from presentation.settings import get_api_key


def test_get_api_key_reads_provider_environment_variable(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")

    assert get_api_key("openai") == "test-key"


def test_get_api_key_rejects_missing_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="ANTHROPIC_API_KEY"):
        get_api_key("anthropic")
