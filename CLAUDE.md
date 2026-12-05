# kyb-agent

A KYB (Know Your Business) compliance assistant. It gathers registry and sanctions evidence, drafts an explainable risk memo, requires a human to approve or reject every decision, and keeps an audit log. The repo is public. Currently a skeleton with a company registry client and no AI features: the above describes the intended design.

## Layout

- `src/kyb_agent/`: package source
  - `models.py`: evidence models with source references
  - `config.py`: settings from the environment
  - `registry/`: registry interface and Companies House client
- `tests/`: tests
- `docs/design.md`: design, component status, open questions
- `docs/glossary.md`: domain terms
- `docs/adr/`, `docs/dr/`: decision records

## Terms and decisions

- Use the terms in `docs/glossary.md`. Add a new domain term there in the same change, and mark it planned if not built.
- Record a technical choice in `docs/adr/`, and a domain, product or compliance choice in `docs/dr/`. Copy `template.md` and add a row to the index.
- Record the reasons and options actually weighed. Label any added later as retrospective, with the date. Ask if unsure. No records for undecided questions.

## Planned architecture

- Case flow controlled by code: registry lookup, sanctions screening, rules, memo, review (see `docs/design.md`)
- Tool calling: a bounded, read-only agent step that follows up gaps
- RAG over public AML policy documents
- Human approval gate before any decision
- Audit log of tool calls, sources and decisions
- Evals

## Invariants

These apply to all code as it is built.

- The model never has a tool that can approve or reject.
- Every fact a tool returns carries a source URL and a `retrieved_at` timestamp.
- The audit log is append-only.

## Commands

- `uv sync`: install dependencies
- `uv run python -m pytest`: run tests
- `uv run ruff check`: lint
- `uv run ruff format`: format
- `uv run pyright`: type check

## Adding a tool

1. Model: Pydantic types, each fact traceable to a source.
2. Interface: a `Protocol` the rest of the code depends on.
3. Implementation: timeouts and explicit error types.
4. Tests: mocked, with made-up companies.
5. `docs/design.md`: add or update the component row.
6. `README.md`: add the data source, with credit and terms.

## Coding rules

- Type hints everywhere (pyright strict).
- Small functions with one job.
- Tests mock all network calls. No network access in tests.
- Run ruff, pyright and tests before committing. Use conventional commit messages, in small commits.

## Public-repo rules

- Never commit secrets. Keys go in `.env` (git-ignored); only `.env.example` with empty placeholders is tracked.
- Public data and made-up test companies only. No real customer data.
- No proprietary or confidential material from any third party.
- Credit each data source and its terms in the README.
