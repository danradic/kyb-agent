from collections.abc import Iterator

import pytest
import respx

from kyb_agent import live_check

BASE = "https://api.company-information.service.gov.uk"
KEY = "made-up-key"


@pytest.fixture(autouse=True)
def environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("KYB_HTTP_TIMEOUT_SECONDS", raising=False)
    monkeypatch.setenv("COMPANIES_HOUSE_API_KEY", KEY)


@pytest.fixture
def api() -> Iterator[respx.MockRouter]:
    with respx.mock(base_url=BASE) as router:
        yield router


def mock_success(api: respx.MockRouter) -> None:
    api.get("/company/00000006").respond(
        json={
            "company_number": "00000006",
            "company_name": "MADE UP SOCIETY",
            "type": "ltd",
            "company_status": "dissolved",
        }
    )
    api.get("/company/00000006/officers").respond(
        json={
            "total_results": 1,
            "items": [{"name": "TESTPERSON, Alex", "officer_role": "director"}],
        }
    )


def test_pass_prints_no_key_or_names(
    api: respx.MockRouter, capsys: pytest.CaptureFixture[str]
) -> None:
    mock_success(api)

    assert live_check.main() == 0

    output = capsys.readouterr().out
    assert output == "PASS: status=dissolved status_detail=None officers=1\n"


def test_registry_error_fails_without_the_key(
    api: respx.MockRouter, capsys: pytest.CaptureFixture[str]
) -> None:
    api.get("/company/00000006").respond(401, text=KEY)

    assert live_check.main() == 1

    output = capsys.readouterr().out
    assert output == "FAIL: UpstreamError: Companies House returned HTTP 401\n"


def test_unexpected_error_prints_only_its_type(
    api: respx.MockRouter, capsys: pytest.CaptureFixture[str]
) -> None:
    api.get("/company/00000006").mock(side_effect=RuntimeError("TESTPERSON, Alex"))

    assert live_check.main() == 1

    assert capsys.readouterr().out == "FAIL: unexpected RuntimeError\n"


def test_missing_key_sends_no_request(
    api: respx.MockRouter,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("COMPANIES_HOUSE_API_KEY")

    assert live_check.main() == 1

    assert capsys.readouterr().out == "FAIL: COMPANIES_HOUSE_API_KEY is not set\n"
    assert not api.calls
