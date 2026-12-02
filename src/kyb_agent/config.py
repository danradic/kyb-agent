"""Typed settings, read from environment variables only."""

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings. Empty variables count as unset."""

    model_config = SettingsConfigDict(env_prefix="KYB_", env_ignore_empty=True, frozen=True)

    companies_house_api_key: SecretStr | None = Field(
        default=None, validation_alias="COMPANIES_HOUSE_API_KEY"
    )
    model_name: str | None = None
    http_timeout_seconds: float = Field(default=10.0, gt=0, allow_inf_nan=False)
