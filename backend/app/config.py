from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_url: str = "http://localhost:5173"
    api_base_url: str = "http://localhost:8000"

    supabase_url: str = ""
    supabase_anon_key: str = ""
    supabase_service_role_key: str = ""

    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_free_price_id: str = ""
    stripe_pro_price_id: str = ""

    agent_model: str = "claude-sonnet-4-6"
    monthly_free_query_limit: int = 10
    monthly_pro_query_limit: int = 500


@lru_cache
def get_settings() -> Settings:
    return Settings()
