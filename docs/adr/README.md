# Architecture Decision Records

Technical choices. Domain, product and compliance choices are in [Decision Records](../dr/README.md).

Copy [template.md](template.md) to the next number. Records are not rewritten: to change a decision, add a new record and mark the old one superseded. Open questions stay in [design.md](../design.md#open-questions).

| Record | Date | Status |
|---|---|---|
| [0001. uv, Python 3.12 and a src layout](0001-uv-python-src-layout.md) | 2026-11-30 | Accepted |
| [0002. Strict pyright and ruff from the start](0002-strict-types-and-lint.md) | 2026-11-30 | Accepted |
| [0003. gitleaks in pre-commit and CI](0003-gitleaks.md) | 2026-11-30 | Accepted |
| [0004. Call the LLM through the provider's own SDK](0004-provider-sdk.md) | 2026-12-02 | Accepted |
| [0005. Check the live registry API in a separate workflow](0005-scheduled-live-check.md) | 2026-12-02 | Accepted |
| [0006. Pin GitHub Actions and verify the gitleaks download](0006-pin-ci-downloads.md) | 2026-12-02 | Accepted |
| [0007. Code controls the order of the case flow](0007-code-controlled-case-flow.md) | 2026-12-05 | Accepted |
