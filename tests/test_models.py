from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from kyb_agent.models import Company, Officer, SourceRef


def test_company_requires_a_source() -> None:
    with pytest.raises(ValidationError):
        Company.model_validate({"number": "ZZ000001", "name": "X Ltd", "company_type": "ltd"})


def test_officer_requires_a_source() -> None:
    with pytest.raises(ValidationError):
        Officer.model_validate({"name": "TESTPERSON, Alex", "role": "director"})


def test_source_rejects_a_timestamp_without_timezone() -> None:
    with pytest.raises(ValidationError):
        SourceRef.model_validate(
            {"url": "https://example.test/company", "retrieved_at": datetime(2026, 1, 1)}
        )


def test_source_cannot_be_changed() -> None:
    source = SourceRef.model_validate(
        {"url": "https://example.test/company", "retrieved_at": datetime(2026, 1, 1, tzinfo=UTC)}
    )

    with pytest.raises(ValidationError):
        source.retrieved_at = datetime(2027, 1, 1, tzinfo=UTC)
