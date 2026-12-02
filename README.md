# kyb-agent

[![CI](https://github.com/danradic/kyb-agent/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/danradic/kyb-agent/actions/workflows/ci.yml)

Compliance analysts spend hours checking company registries and sanctions lists to onboard a single business. `kyb-agent` is planned as a Know Your Business (KYB) assistant that will gather that evidence, draft an explainable risk memo, and leave every decision to a human, who approves or rejects it. Every step will be recorded in an audit log.

## Status

Work in progress. This is a skeleton: project tooling, CI and docs only. There are no AI features yet.

| Component | Status |
|---|---|
| Project tooling and CI | Done |
| Company registry lookup | Planned |
| Sanctions screening | Planned |
| Policy retrieval (RAG) | Planned |
| Risk memo drafting | Planned |
| Human approval gate | Planned |
| Audit log | Planned |
| Evals | Planned |

## Planned architecture

- Tool calling for company registry lookup and sanctions screening
- RAG over public AML policy documents
- Human approval gate: nothing is decided without an analyst
- Audit log of every tool call, source and decision
- Evals for retrieval quality, memo faithfulness and screening accuracy

See [docs/design.md](docs/design.md) for goals, decisions and open questions.

## How to run

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12.

```bash
uv sync                  # install dependencies
uv run python -m pytest  # tests
uv run ruff check        # lint
uv run ruff format       # format
uv run pyright           # type check
uv run pre-commit install  # enable secret scanning + lint hooks
```

Copy `.env.example` to `.env` and add your own keys when AI features land. `.env` is git-ignored.

## Data sources & terms

_Placeholder._ Each data source and its terms of use will be listed here, with credit, as it is added.

## Disclaimer

This project uses only public data and made-up test companies. It contains no real customer data and is not legal advice.

## License

[MIT](LICENSE)
