from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "SnipeOps API"
    app_env: str = "development"
    app_version: str = "0.1.0"
    api_prefix: str = "/api/v1"
    debug: bool = False

    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/snipeops"

    snipeit_base_url: str = Field(default="https://snipeit.example.com/api/v1")
    snipeit_token: str = Field(default="changeme")
    snipeit_timeout_seconds: float = 15.0

    auth_header_name: str = "X-User"
    auth_role_header_name: str = "X-Role"

    output_dir: Path = Path("/tmp/snipeops")


@lru_cache
def get_settings() -> Settings:
    return Settings()
