"""Company registry access."""

from kyb_agent.registry.base import (
    CompanyNotFoundError,
    CompanyRegistry,
    InvalidCompanyNumberError,
    RateLimitedError,
    RegistryError,
    UpstreamError,
)
from kyb_agent.registry.companies_house import CompaniesHouseRegistry

__all__ = [
    "CompaniesHouseRegistry",
    "CompanyNotFoundError",
    "CompanyRegistry",
    "InvalidCompanyNumberError",
    "RateLimitedError",
    "RegistryError",
    "UpstreamError",
]
