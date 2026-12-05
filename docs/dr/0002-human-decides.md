# 0002. A human decides every case

## Status

Accepted

## Date

2026-11-30

## Context

KYB decisions are high-stakes, and a human is to be accountable for every one (rationale recorded 2026-12-02, commit 14952ed).

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- Automated decisions for low-risk cases.
- The model decides and a human samples afterwards.

## Decision

A human approves or rejects every case. The model never has a tool that can approve or reject (recorded 2026-12-02). Automated onboarding decisions are a non-goal.

Retrospective comparison (2026-12-05), using that rationale: a human on every case over either, because errors are high-stakes and each decision needs someone accountable.

## Consequences

Throughput is limited by analysts. Reviewers may approve drafts without checking them. The approval gate is not built yet.
