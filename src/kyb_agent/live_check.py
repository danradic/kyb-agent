"""Check the registry client against the live Companies House API.

Run with `python -m kyb_agent.live_check`. Output may end up in public logs, so it never
includes the API key, officer details or response bodies.
"""

import asyncio
import sys

import httpx
from pydantic import SecretStr

from kyb_agent.config import Settings
from kyb_agent.registry import CompaniesHouseRegistry, RegistryError

# The example number in the Companies House authorisation guide.
COMPANY_NUMBER = "00000006"


async def check(api_key: SecretStr, timeout_seconds: float) -> str:
    """Look up one company and its officers, and summarise without personal data."""
    async with httpx.AsyncClient() as client:
        registry = CompaniesHouseRegistry(client, api_key, timeout_seconds)
        company = await registry.get_company(COMPANY_NUMBER)
        result = await registry.list_officers(COMPANY_NUMBER)
    return (
        f"status={company.status} status_detail={company.status_detail} "
        f"officers={len(result.officers)}"
    )


def main() -> int:
    """Return 0 if the live lookup worked, otherwise 1."""
    try:
        settings = Settings()
        key = settings.companies_house_api_key
        if key is None:
            print("FAIL: COMPANIES_HOUSE_API_KEY is not set")
            return 1
        summary = asyncio.run(check(key, settings.http_timeout_seconds))
    except RegistryError as error:
        print(f"FAIL: {type(error).__name__}: {error}")
        return 1
    except Exception as error:
        # An unexpected message or traceback could quote data, so print the type only.
        print(f"FAIL: unexpected {type(error).__name__}")
        return 1
    print(f"PASS: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
