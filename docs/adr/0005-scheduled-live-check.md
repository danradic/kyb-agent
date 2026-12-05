# 0005. Check the live registry API in a separate workflow

## Status

Accepted

## Date

2026-12-02

## Context

CI tests use mocked responses and no key, so they cannot detect changes in the live API.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [Recorded responses (VCR.py)](https://vcrpy.readthedocs.io/en/latest/): replayed offline.
- [Contract testing (Pact)](https://docs.pact.io/): contracts generated from consumer tests.
- Live calls inside CI.

## Decision

Run the live check in its own workflow, weekly and on demand. CI stays mocked and keyless.

Retrospective comparison (2026-12-05): a live check over replayed recordings or consumer-side contracts because neither, by itself, shows that the live third-party API has changed. A separate workflow over live calls in CI keeps the key away from pull requests.

## Consequences

A second API key is stored in GitHub. Logs are public, so output is minimal. Each run, including the weekly one, waits for the owner's approval, which protects the key; an unapproved run checks nothing. The check looks up one company, so its coverage is narrow.
