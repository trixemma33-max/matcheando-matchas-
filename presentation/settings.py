import os

from dotenv import load_dotenv

load_dotenv()

_API_KEY_NAMES = {
    "anthropic": "ANTHROPIC_API_KEY",
    "openai": "OPENAI_API_KEY",
    "stock": "STOCK_API_KEY",
}


def get_api_key(provider: str) -> str:
    """Return a configured provider API key without exposing it in logs."""
    try:
        variable_name = _API_KEY_NAMES[provider.lower()]
    except KeyError as error:
        raise ValueError(f"Unsupported API key provider: {provider}") from error

    api_key = os.getenv(variable_name, "").strip()
    if not api_key:
        raise RuntimeError(f"Missing required environment variable: {variable_name}")
    return api_key
