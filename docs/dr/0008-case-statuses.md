# 0008. Case statuses follow common vendor naming

## Status

Accepted

## Date

2026-12-05

## Context

A planned case needs statuses. No official standard was found: the UK regulations read name none, and vendors differ.

## Options considered

- `PENDING`, `IN_REVIEW`, `INFORMATION_REQUESTED`, `APPROVED`, `REJECTED`, with processing progress recorded separately.
- More detailed states: `CREATED`, `GATHERING`, `DRAFTING`, `AWAITING_REVIEW`, `INFO_REQUESTED`, `APPROVED`, `REJECTED`, `FAILED`.

## Decision

The first option, because it follows vendor status naming more closely, which the project owner prefers.

The sample was small ([HIFI](https://docs.hifi.com/kyc/kyb-status), [Tazapay](https://support.tazapay.com/what-do-tazapay-kyb-statuses-mean), [Bridge](https://support.bridge.xyz/articles/6523574169-what-kyc-and-kyb-statuses-should-i-expect), read 2026-12-05) and none of them uses exactly this set. Vendors differ in meaning as well as names: Tazapay uses "Pending" when more documents or answers are needed, which here is `INFORMATION_REQUESTED`.

## Consequences

The status no longer shows whether a case is gathering, drafting or has failed, so processing progress must be recorded separately. Decided cases do not reopen. None of this is built yet.
