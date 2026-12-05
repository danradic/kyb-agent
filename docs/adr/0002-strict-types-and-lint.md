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

pyright over mypy because the aim is strict checking from the start, not gradual adoption, and it is standards-based. [Ruff](https://docs.astral.sh/ruff/) over separate tools because it replaces them with one.

## Consequences

More upfront annotation work.
