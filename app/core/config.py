from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    postgres_db: str = "llm_twin"
    postgres_user: str = "llm_twin"
    postgres_password: SecretStr
    postgres_port: int = 5432
    postgres_host: str = "localhost"

    redis_port: int = 6379
    redis_host: str = "localhost"
    redis_port: int = 6379


    qdrant_host: str = "localhost"
    qdrant_http_port: int = 6333
    qdrant_grpc_port: int = 6334




@lru_cache
def get_settings() -> Settings:
    return Settings()

