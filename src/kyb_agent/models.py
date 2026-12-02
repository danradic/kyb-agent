"""Evidence models. Every fact is traceable to the source it came from."""

from datetime import date

from pydantic import AwareDatetime, BaseModel, ConfigDict, HttpUrl


class _Frozen(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class SourceRef(_Frozen):
    """Where and when a fact was retrieved."""

    url: HttpUrl
    retrieved_at: AwareDatetime


class Company(_Frozen):
    """A company as recorded by a registry."""

    number: str
    name: str
    company_type: str
    status: str | None = None
    status_detail: str | None = None
    incorporated_on: date | None = None
    dissolved_on: date | None = None
    source: SourceRef


class Officer(_Frozen):
    """A company officer. Holds only what is needed to identify the appointment."""

    name: str
    role: str
    appointed_on: date | None = None
    resigned_on: date | None = None
    source: SourceRef


class OfficerList(_Frozen):
    """The result of an officer lookup. It has a source even when there are no officers."""

    company_number: str
    officers: tuple[Officer, ...]
    source: SourceRef
