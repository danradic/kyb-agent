import asyncio
import base64
from collections.abc import Awaitable, Callable, Iterator
from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest
import respx
from pydantic import SecretStr

from kyb_agent.registry import (
    CompaniesHouseRegistry,
    CompanyNotFoundError,
    InvalidCompanyNumberError,
    RateLimitedError,
    UpstreamError,
)

FIXTURES = Path(__file__).parent / "fixtures"
BASE = "https://api.company-information.service.gov.uk"
NOW = datetime(2026, 1, 2, 3, 4, tzinfo=UTC)
PROFILE_PATH = "/company/ZZ000001"
OFFICERS_PATH = "/company/ZZ000001/officers"


def fixture(name: str) -> bytes:
    return (FIXTURES / name).read_bytes()


def run[T](
    call: Callable[[CompaniesHouseRegistry], Awaitable[T]], follow_redirects: bool = False
) -> T:
    async def main() -> T:
        async with httpx.AsyncClient(follow_redirects=follow_redirects) as client:
            registry = CompaniesHouseRegistry(client, SecretStr("made-up-key"), clock=lambda: NOW)
            return await call(registry)

    return asyncio.run(main())


@pytest.fixture
def api() -> Iterator[respx.MockRouter]:
    """Intercept all HTTP traffic. An unmocked request fails the test."""
    with respx.mock(base_url=BASE) as router:
        yield router


def test_get_company(api: respx.MockRouter) -> None:
    route = api.get(PROFILE_PATH).respond(content=fixture("company_profile.json"))

    company = run(lambda r: r.get_company(" zz000001 "))

    assert company.name == "BRACKENFOLD TRADING LTD"
    assert company.status == "active"
    assert company.incorporated_on == date(2019, 4, 1)
    assert company.dissolved_on is None
    assert str(company.source.url) == BASE + PROFILE_PATH
    assert company.source.retrieved_at == NOW
    expected = "Basic " + base64.b64encode(b"made-up-key:").decode()
    assert route.calls.last.request.headers["Authorization"] == expected


def test_list_officers_follows_pages(api: respx.MockRouter) -> None:
    api.get(OFFICERS_PATH, params={"start_index": "0"}).respond(
        content=fixture("officers_page_1.json")
    )
    api.get(OFFICERS_PATH, params={"start_index": "1"}).respond(
        content=fixture("officers_page_2.json")
    )

    result = run(lambda r: r.list_officers("ZZ000001"))

    officers = result.officers
    assert [o.name for o in officers] == ["TESTPERSON, Alex", "EXAMPLE, Sam"]
    assert officers[1].resigned_on == date(2024, 6, 30)
    assert "start_index=1" in str(officers[1].source.url)
    assert officers[0].source.retrieved_at == NOW


def test_list_officers_never_returns_a_partial_list(api: respx.MockRouter) -> None:
    api.get(OFFICERS_PATH).respond(json={"total_results": 3, "items": []})

    with pytest.raises(UpstreamError):
        run(lambda r: r.list_officers("ZZ000001"))


@pytest.mark.parametrize(
    ("status", "error"),
    [
        (404, CompanyNotFoundError),
        (429, RateLimitedError),
        (401, UpstreamError),
        (500, UpstreamError),
        (302, UpstreamError),
    ],
)
def test_error_statuses(api: respx.MockRouter, status: int, error: type[Exception]) -> None:
    api.get(PROFILE_PATH).respond(status)

    with pytest.raises(error):
        run(lambda r: r.get_company("ZZ000001"))


@pytest.mark.parametrize("body", [b"<html>", b"{}", b'{"company_name": "X"}'])
def test_malformed_profile(api: respx.MockRouter, body: bytes) -> None:
    api.get(PROFILE_PATH).respond(content=body)

    with pytest.raises(UpstreamError, match="malformed"):
        run(lambda r: r.get_company("ZZ000001"))


def test_malformed_officer_list(api: respx.MockRouter) -> None:
    api.get(OFFICERS_PATH).respond(json={"items": [{"name": "TESTPERSON, Alex"}]})

    with pytest.raises(UpstreamError, match="malformed"):
        run(lambda r: r.list_officers("ZZ000001"))


def test_timeout_is_an_upstream_error(api: respx.MockRouter) -> None:
    api.get(PROFILE_PATH).mock(side_effect=httpx.ConnectTimeout("timed out"))

    with pytest.raises(UpstreamError, match="ConnectTimeout"):
        run(lambda r: r.get_company("ZZ000001"))


@pytest.mark.parametrize("number", ["", "../search", "ZZ000001?x=1", "123456789", "6", "1234567"])
def test_invalid_number_sends_no_request(api: respx.MockRouter, number: str) -> None:
    with pytest.raises(InvalidCompanyNumberError):
        run(lambda r: r.get_company(number))

    assert not api.calls


def test_status_detail_is_kept(api: respx.MockRouter) -> None:
    api.get(PROFILE_PATH).respond(
        json={
            "company_number": "ZZ000001",
            "company_name": "BRACKENFOLD TRADING LTD",
            "type": "ltd",
            "company_status": "active",
            "company_status_detail": "active-proposal-to-strike-off",
        }
    )

    company = run(lambda r: r.get_company("ZZ000001"))

    assert company.status_detail == "active-proposal-to-strike-off"


def test_empty_officer_list_still_has_a_source(api: respx.MockRouter) -> None:
    api.get(OFFICERS_PATH).respond(json={"total_results": 0, "items": []})

    result = run(lambda r: r.list_officers("ZZ000001"))

    assert result.officers == ()
    assert result.company_number == "ZZ000001"
    assert OFFICERS_PATH in str(result.source.url)
    assert result.source.retrieved_at == NOW


def test_redirect_is_not_followed_even_if_the_client_allows_it(api: respx.MockRouter) -> None:
    api.get(PROFILE_PATH).respond(301, headers={"Location": "/company/ZZ000002"})
    # An unregistered redirect target would raise if it were requested.

    with pytest.raises(UpstreamError, match="301"):
        run(lambda r: r.get_company("ZZ000001"), follow_redirects=True)

    assert len(api.calls) == 1


def test_record_for_another_company_is_rejected(api: respx.MockRouter) -> None:
    api.get("/company/ZZ000002").respond(content=fixture("company_profile.json"))

    with pytest.raises(UpstreamError, match="different company"):
        run(lambda r: r.get_company("ZZ000002"))
