from functools import lru_cache
from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    app_name: str = "ZhuMeng RL-RAG Workflow"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    backend_cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    database_url: str = f"sqlite:///{(BASE_DIR / 'backend_data' / 'zhumeng.db').as_posix()}"
    vector_store_provider: str = "chroma"
    vector_store_path: str = "./data/processed/embeddings/chroma_store"
    embedding_provider: str = "mock"
    log_level: str = "INFO"
    project_root: Path = BASE_DIR

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("backend_cors_origins", mode="before")
    @classmethod
    def split_origins(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
