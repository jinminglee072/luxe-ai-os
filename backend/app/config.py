from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application configuration, loaded from environment variables / .env.
    Never commit real values — see .env.example.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    database_url: str = "postgresql://postgres:postgres@localhost:5432/luxe"
    supabase_url: str | None = None
    supabase_key: str | None = None
    anthropic_api_key: str | None = None
    openai_api_key: str | None = None


settings = Settings()
