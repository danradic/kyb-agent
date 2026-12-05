# 0006. Return the full officer list or fail

## Status

Accepted

## Date

2026-12-02

## Context

Companies House returns officers in pages.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- Return a partial list with a warning flag.
- Return the first page only.

## Decision

An officer lookup returns every officer, including resigned ones, or raises an error. Never a partial list.

Retrospective comparison (2026-12-05): failing over a partial list because a missing officer could be missed in screening, and a flag can be ignored.

## Consequences

A failed page, or a list longer than the page cap, fails the whole lookup.
