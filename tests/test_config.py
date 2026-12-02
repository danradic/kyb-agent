import pytest
from pydantic import ValidationError

from kyb_agent.config import Settings

VARIABLES = ("COMPANIES_HOUSE_API_KEY", "KYB_MODEL_NAME", "KYB_HTTP_TIMEOUT_SECONDS")


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in VARIABLES:
        monkeypatch.delenv(name, raising=False)


def test_defaults_when_nothing_is_set() -> None:
    settings = Settings()

    assert settings.companies_house_api_key is None
    assert settings.model_name is None
    assert settings.http_timeout_seconds == 10.0


def test_reads_environment_and_hides_the_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("COMPANIES_HOUSE_API_KEY", "made-up-key")
    monkeypatch.setenv("KYB_HTTP_TIMEOUT_SECONDS", "3")

    settings = Settings()

    assert settings.companies_house_api_key is not None
    assert settings.companies_house_api_key.get_secret_value() == "made-up-key"
    assert "made-up-key" not in repr(settings)
    assert settings.http_timeout_seconds == 3.0


def test_empty_variables_count_as_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in VARIABLES:
        monkeypatch.setenv(name, "")

    assert Settings().http_timeout_seconds == 10.0


@pytest.mark.parametrize("value", ["0", "-1", "inf", "nan"])
def test_rejects_an_unusable_timeout(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("KYB_HTTP_TIMEOUT_SECONDS", value)

    with pytest.raises(ValidationError):
        Settings()
