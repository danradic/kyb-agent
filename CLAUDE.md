# kyb-agent

A KYB (Know Your Business) compliance assistant. It gathers registry and sanctions evidence, drafts an explainable risk memo, requires a human to approve or reject every decision, and keeps an audit log. The repo is public. Currently a skeleton with no AI features: the above describes the intended design.

## Planned architecture

- Tool calling: company registry lookup and sanctions screening
- RAG over public AML policy documents
- Human approval gate before any decision
- Audit log of tool calls, sources and decisions
- Evals

Source lives in `src/kyb_agent/`, tests in `tests/`, design notes in `docs/design.md`.

## Commands

- `uv sync`: install dependencies
- `uv run pytest`: run tests
- `uv run ruff check`: lint
- `uv run ruff format`: format
- `uv run pyright`: type check

On this Windows machine `uv run pytest` is blocked by Application Control; use `uv run python -m pytest` locally.

If `python.exe` in `.venv` is blocked too, rebuild `.venv` with a signed python.org Python 3.12: remove `.venv`, run `py -3.12 -m venv .venv`, then `uv sync --locked`.

## Coding rules

- Type hints everywhere (pyright strict).
- Small functions with one job.
- Tests mock external APIs. No network access in tests.
- Run ruff and pyright before committing. Use conventional commit messages, in small commits.

## Public-repo rules

- Never commit secrets. Keys go in `.env` (git-ignored); only `.env.example` with empty placeholders is tracked.
- Public data and made-up test companies only. No real customer data.
- No proprietary or confidential material from any third party.
- Credit each data source and its terms in the README.
