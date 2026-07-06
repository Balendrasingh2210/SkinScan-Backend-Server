"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # OpenRouter
    openrouter_api_key: str = ""
    openrouter_base_url: str = "https://openrouter.ai/api/v1"

    # Sent as optional attribution headers to OpenRouter (recommended, not required).
    app_url: str = "http://localhost:8000"
    app_title: str = "SkinScan"

    # Default model used when the request body does not specify one.
    default_model: str = "google/gemini-2.5-flash"

    # Upstream request timeout in seconds.
    request_timeout: float = 60.0

    # Firebase — provide exactly one of these two:
    # Path to the service account JSON file downloaded from Firebase Console.
    firebase_credentials_path: str = ""
    # The raw JSON content of the service account file (useful for env-based deploys).
    firebase_credentials_json: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
