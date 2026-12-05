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

A source on each fact over these because each claim can then be checked by code, and the model cannot make up where a fact came from.

## Consequences

Models require a `SourceRef`. A Companies House source URL is an API request that needs a key to open.
