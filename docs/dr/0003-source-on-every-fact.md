# 0003. Every fact carries its source

## Status

Accepted

## Date

2026-12-02

## Context

Evidence is to be gathered with sources cited.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- One source list per memo or run.
- Citations written by the model.

## Decision

Every fact a tool returns carries a source URL and a `retrieved_at` timestamp.

Retrospective comparison (2026-12-05): a source on each fact over these so that code will be able to check that a citation exists.

## Consequences

This cannot show that a memo reads a source correctly. Pydantic models require a `SourceRef`. A Companies House source URL is an API request that needs a key to open.
