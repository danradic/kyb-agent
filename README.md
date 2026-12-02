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

Each data source and its terms of use are listed here, with credit, as it is added.

### UK Companies House Public Data API

Company and officer data from [Companies House](https://developer.company-information.service.gov.uk/). Terms checked on 2026-12-02.

- **Reuse:** Companies House [states](https://www.gov.uk/guidance/companies-house-data-products): "We impose no rules or requirements on how the information on the public register is used". Users remain responsible for data protection, copyright and other law. No API-specific licence statement was found.
- **Rate limit:** [600 requests per five minutes](https://developer-specs.company-information.service.gov.uk/guides/rateLimiting).
- **API key:** required ([authorisation guide](https://developer-specs.company-information.service.gov.uk/guides/authorisation)).
- **Personal data:** officer records name real people. This repository stores none; tests use made-up companies.

## Disclaimer

This project uses only public data and made-up test companies. It contains no real customer data and is not legal advice.

## License

[MIT](LICENSE)
