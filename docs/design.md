# Design

## Problem

KYB onboarding requires analysts to check company registries and sanctions lists by hand, then write up a risk assessment. It is slow, repetitive and hard to audit.

## Goals / Non-goals

**Goals**
- Gather registry and sanctions evidence automatically, with sources cited.
- Draft an explainable risk memo grounded in that evidence and in public AML policy.
- Require a human to approve or reject every decision.
- Keep a complete audit log.
- Measure quality with evals.

**Non-goals**
- Making automated onboarding decisions.
- Handling real customer data.
- Providing legal advice.

## Architecture

_Placeholder. To be filled in as components are built._

## Decisions log

| Date | Decision | Why | Trade-off |
|------|----------|-----|-----------|
| 2026-11-30 | Use uv, Python 3.12, src layout | Fast, reproducible installs; src layout avoids accidental imports | Contributors need uv |
| 2026-11-30 | Strict pyright and ruff from day one | Cheaper to keep types clean than to retrofit | More upfront annotation work |
| 2026-11-30 | gitleaks in pre-commit and CI | The repo is public; secrets must never land in history | Slightly slower commits |

## Open questions

- Which company registries and sanctions lists are usable under their terms?
- Which public AML policy documents go into the RAG corpus?
- How should evals score memo faithfulness?
