from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl


class Settings(BaseSettings):
    openai_api_key: str | None = None
    app_secret_key: str = "change_me_secure"

    linkedin_client_id: str | None = None
    linkedin_client_secret: str | None = None
    linkedin_redirect_uri: str = "http://localhost:8000/api/auth/linkedin/callback"

    database_url: str = "sqlite:///./app.db"

    newsapi_api_key: str | None = None
    backend_cors_origins: AnyHttpUrl | str = "http://localhost:3000"

    scheduler_tz: str = "UTC"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
