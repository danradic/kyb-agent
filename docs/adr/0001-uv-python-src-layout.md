# 0001. uv, Python 3.12 and a src layout

## Status

Accepted

## Date

2026-11-30

## Context

The project needed an install tool, a Python version and a package layout.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [Poetry](https://python-poetry.org/docs/): dependency management, lockfile and packaging.
- A flat layout instead of src.

## Decision

Use uv, Python 3.12 and a src layout. uv gives fast, reproducible installs, and a src layout avoids accidental imports.

uv over Poetry because one fast tool also installs Python versions as well as locking dependencies. src over a flat layout to avoid accidental imports.

## Consequences

Contributors need uv.
