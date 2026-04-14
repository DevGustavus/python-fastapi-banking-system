from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "API Bancaria Assincrona"
    app_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"

    environment: str = "development"
    secret_key: str = "change-me-in-production"
    access_token_expire_minutes: int = 60 * 24

    database_url: str | None = None
    sqlite_db_path: str = "./banking.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    @property
    def uri_banco_sqlalchemy(self) -> str:
        if self.database_url:
            return self._normalizar_url_banco(self.database_url)
        return f"sqlite+aiosqlite:///{self.sqlite_db_path}"

    @staticmethod
    def _normalizar_url_banco(raw_url: str) -> str:
        if raw_url.startswith("postgres://"):
            return raw_url.replace("postgres://", "postgresql+asyncpg://", 1)
        if raw_url.startswith("postgresql://"):
            return raw_url.replace("postgresql://", "postgresql+asyncpg://", 1)
        return raw_url


@lru_cache
def obter_configuracoes() -> Settings:
    return Settings()
