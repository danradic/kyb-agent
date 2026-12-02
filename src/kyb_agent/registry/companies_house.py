"""UK Companies House Public Data API client.

Field names follow the official specification at
https://developer-specs.company-information.service.gov.uk/
"""

import re
from collections.abc import Callable
from datetime import UTC, date, datetime
from http import HTTPStatus

import httpx
from pydantic import BaseModel, SecretStr, ValidationError

from kyb_agent.models import Company, Officer, OfficerList, SourceRef
from kyb_agent.registry.base import (
    CompanyNotFoundError,
    InvalidCompanyNumberError,
    RateLimitedError,
    UpstreamError,
)

BASE_URL = "https://api.company-information.service.gov.uk"
PAGE_SIZE = 50
MAX_OFFICER_PAGES = 20
_COMPANY_NUMBER = re.compile(r"[A-Z0-9]{8}")


class _CompanyPayload(BaseModel):
    company_number: str
    company_name: str
    type: str
    company_status: str | None = None
    company_status_detail: str | None = None
    date_of_creation: date | None = None
    date_of_cessation: date | None = None


class _OfficerPayload(BaseModel):
    name: str
    officer_role: str
    appointed_on: date | None = None
    resigned_on: date | None = None


class _OfficerPagePayload(BaseModel):
    items: list[_OfficerPayload]
    total_results: int


def _utc_now() -> datetime:
    return datetime.now(UTC)


def _normalise_number(company_number: str) -> str:
    """Validate before the value is placed in a URL path."""
    number = company_number.strip().upper()
    if not _COMPANY_NUMBER.fullmatch(number):
        raise InvalidCompanyNumberError(
            "Company number must be 8 letters or digits, including any leading zeros"
        )
    return number


def _check_status(response: httpx.Response) -> None:
    if response.status_code == HTTPStatus.NOT_FOUND:
        raise CompanyNotFoundError("Company not found")
    if response.status_code == HTTPStatus.TOO_MANY_REQUESTS:
        raise RateLimitedError("Companies House rate limit exceeded")
    if response.status_code != HTTPStatus.OK:
        raise UpstreamError(f"Companies House returned HTTP {response.status_code}")


def _parse[PayloadT: BaseModel](model: type[PayloadT], response: httpx.Response) -> PayloadT:
    try:
        return model.model_validate_json(response.content)
    except ValidationError:
        # The validation detail can quote personal data, so it is not chained.
        raise UpstreamError("Companies House sent a malformed response") from None


class CompaniesHouseRegistry:
    """A `CompanyRegistry` backed by Companies House. The caller owns the HTTP client."""

    def __init__(
        self,
        client: httpx.AsyncClient,
        api_key: SecretStr,
        timeout_seconds: float = 10.0,
        clock: Callable[[], datetime] = _utc_now,
    ) -> None:
        self._client = client
        self._auth = httpx.BasicAuth(api_key.get_secret_value(), "")
        self._timeout = timeout_seconds
        self._clock = clock

    async def get_company(self, company_number: str) -> Company:
        number = _normalise_number(company_number)
        response = await self._get(f"/company/{number}")
        payload = _parse(_CompanyPayload, response)
        if payload.company_number.upper() != number:
            raise UpstreamError("Companies House returned a different company")
        return Company(
            number=payload.company_number,
            name=payload.company_name,
            company_type=payload.type,
            status=payload.company_status,
            status_detail=payload.company_status_detail,
            incorporated_on=payload.date_of_creation,
            dissolved_on=payload.date_of_cessation,
            source=self._source(response),
        )

    async def list_officers(self, company_number: str) -> OfficerList:
        """Return all officers, including resigned ones, or raise. Never a partial list.

        The result's source is the first page. Each officer cites the page it came from.
        """
        number = _normalise_number(company_number)
        officers: list[Officer] = []
        first_source: SourceRef | None = None
        for _ in range(MAX_OFFICER_PAGES):
            page, total, source = await self._officer_page(number, start_index=len(officers))
            first_source = first_source or source
            officers.extend(page)
            if len(officers) >= total:
                return OfficerList(
                    company_number=number, officers=tuple(officers), source=first_source
                )
            if not page:
                break
        raise UpstreamError("Could not retrieve the complete officer list")

    async def _officer_page(
        self, number: str, start_index: int
    ) -> tuple[list[Officer], int, SourceRef]:
        response = await self._get(
            f"/company/{number}/officers",
            params={"items_per_page": PAGE_SIZE, "start_index": start_index},
        )
        payload = _parse(_OfficerPagePayload, response)
        source = self._source(response)
        officers = [
            Officer(
                name=item.name,
                role=item.officer_role,
                appointed_on=item.appointed_on,
                resigned_on=item.resigned_on,
                source=source,
            )
            for item in payload.items
        ]
        return officers, payload.total_results, source

    async def _get(self, path: str, params: dict[str, int] | None = None) -> httpx.Response:
        try:
            response = await self._client.get(
                f"{BASE_URL}{path}",
                params=params,
                auth=self._auth,
                timeout=self._timeout,
                follow_redirects=False,
            )
        except httpx.HTTPError as error:
            raise UpstreamError(
                f"Companies House request failed: {type(error).__name__}"
            ) from error
        _check_status(response)
        return response

    def _source(self, response: httpx.Response) -> SourceRef:
        return SourceRef.model_validate(
            {"url": str(response.request.url), "retrieved_at": self._clock()}
        )
