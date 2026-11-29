from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    buni_consumer_key: SecretStr | None = Field(
        default=None,
        validation_alias="KCB_BUNI_CONSUMER_KEY",
    )
    buni_consumer_secret: SecretStr | None = Field(
        default=None,
        validation_alias="KCB_BUNI_CONSUMER_SECRET",
    )
    buni_token_url: str = Field(
        default="https://accounts.buni.kcbgroup.com/oauth2/token",
        validation_alias="KCB_BUNI_TOKEN_URL",
    )
    buni_revoke_url: str = Field(
        default="https://accounts.buni.kcbgroup.com/oauth2/revoke",
        validation_alias="KCB_BUNI_REVOKE_URL",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
