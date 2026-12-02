---
name: review-repo
description: Review the repository as a new reader skimming it for a couple of minutes, checking clarity, gaps, overclaims and mismatches with the code. Use when asked to review the repo or its docs.
---

# Review the repo as a new reader

Read as a reviewer, contributor or compliance-team user who has a couple of minutes. Start with `README.md`, then `docs/design.md`, then skim the source and tests.

Report, with file and line references:

1. **Purpose**: is it clear what the tool does and for whom?
2. **Missing**: what would the reader expect and not find?
3. **Overclaimed**: what is stated as working but is not backed by code and tests?
4. **Mismatched**: where do the docs, status tables, commands and code disagree?

End with the three most important fixes. Report only: do not edit files unless asked.
