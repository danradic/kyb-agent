# 0002. Strict pyright and ruff from the start

## Status

Accepted

## Date

2026-11-30

## Context

Keeping types clean is cheaper than retrofitting them.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [mypy](https://mypy.readthedocs.io/en/stable/): type checker designed for gradual typing.
- Separate linting and formatting tools such as Flake8, Black and isort.
- Adding strictness later.

## Decision

Run pyright in strict mode and ruff from day one.

Retrospective comparison (2026-12-05): pyright over mypy is a close call, as mypy also has a strict mode; on review, pyright is preferred for its focus on standards and performance. [Ruff](https://docs.astral.sh/ruff/) over separate tools because it replaces them with one. Strict from the start over adding it later because keeping types clean is cheaper than retrofitting them.

## Consequences

More upfront annotation work.
