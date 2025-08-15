from typing import Optional, Union
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)

    openai_api_key: Optional[str] = None
    app_secret_key: str = "change_me_secure"

    linkedin_client_id: Optional[str] = None
    linkedin_client_secret: Optional[str] = None
    linkedin_redirect_uri: str = "http://localhost:8000/api/auth/linkedin/callback"

    database_url: str = "sqlite:///./app.db"

    newsapi_api_key: Optional[str] = None
    backend_cors_origins: str = "http://localhost:3000"

    scheduler_tz: str = "UTC"


settings = Settings()
