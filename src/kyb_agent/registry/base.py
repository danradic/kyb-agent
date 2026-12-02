"""The registry interface and its errors."""

from typing import Protocol

from kyb_agent.models import Company, OfficerList


class RegistryError(Exception):
    """Base class for registry failures."""


class InvalidCompanyNumberError(RegistryError):
    """The company number is not in an accepted format."""


class CompanyNotFoundError(RegistryError):
    """The registry has no record for the company number."""


class RateLimitedError(RegistryError):
    """The registry rejected the request because of its rate limit."""


class UpstreamError(RegistryError):
    """The registry failed, was unreachable or sent an unusable response."""


class CompanyRegistry(Protocol):
    """Read-only access to a company registry."""

    async def get_company(self, company_number: str) -> Company: ...

    async def list_officers(self, company_number: str) -> OfficerList: ...
