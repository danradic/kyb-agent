# 0004. The audit log is append-only

## Status

Accepted

## Date

2026-12-02

## Context

The design calls for a complete audit log.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- An ordinary editable table or file.
- [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) for all application state.
- Storage-enforced write-once, such as [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html).

## Decision

The audit log is append-only.

Retrospective comparison (2026-12-05): append-only over editable records so history is not rewritten in normal use. Over event sourcing because only the audit trail needs it. Over write-once storage because it would tie the project to infrastructure it does not have. This alone does not make the log tamper-proof.

## Consequences

The audit log is not built yet.
