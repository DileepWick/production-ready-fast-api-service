from functools import lru_cache

from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Production Ready FastAPI Service"
    debug: bool = False


@lru_cache
def get_settings() -> Settings:
    try:
        return Settings()
    except ValidationError as exc:
        problems = "\n".join(
            f"  {str(error['loc'][0]).upper()}: {error['msg']}"
            for error in exc.errors()
        )
        raise SystemExit(
            f"Invalid settings (check your .env or environment variables):\n{problems}"
        ) from None
