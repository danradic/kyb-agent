---
name: update-design-doc
description: Update docs/design.md after a code change - architecture, component status and the limitations table, and record decisions and terms. Use after adding, changing or removing behaviour in src/ or tests/.
---

# Update the design doc

1. Read the change (`git diff` or the commits in question) and `docs/design.md`.
2. Update the Architecture section and component status table. Keep unbuilt parts labelled planned.
3. For each real design choice, add a record from `template.md` in `docs/adr/` (technical) or `docs/dr/` (domain, product, compliance) and a row in its index. Record the reasons and options actually weighed, and label any added later as retrospective; ask if unsure. Add new domain terms to `docs/glossary.md`.
4. Update the limitations table's Status and Evidence columns:
   - **Built**: implemented and covered by a test or eval. Cite the file paths.
   - **Partial**: some of it exists. Say what is missing.
   - **Planned**: not in the code.
5. Keep the README status table identical to the component table.

## Rules

- Never claim something is implemented unless both the code and the tests exist. Open the cited files to check.
- When unsure, use the lower status.
- Do not invent metrics or eval results.
