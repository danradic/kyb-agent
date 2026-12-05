# 0005. Public data and made-up test companies only

## Status

Accepted

## Date

2026-11-30

## Context

The repo is public.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- Real customer or case data.
- Anonymised customer data.
- Real companies as test fixtures.

## Decision

Use only public data and made-up test companies. No real customer data.

Retrospective comparison (2026-12-05): made-up companies over these because the repo is public. Customer data must not be published and anonymisation can fail; real companies as fixtures would put officers' personal data in the repo. The live check queries one real company but stores no records; on success its public log shows only the company status, status detail and an officer count, and on failure an error type and sometimes a message.

## Consequences

Tests use made-up companies and mocked responses.
