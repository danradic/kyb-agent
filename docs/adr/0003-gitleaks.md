# 0003. gitleaks in pre-commit and CI

## Status

Accepted

## Date

2026-11-30

## Context

The repo is public, and secrets must never land in history.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [TruffleHog](https://github.com/trufflesecurity/trufflehog): also verifies whether found secrets are live.
- [detect-secrets](https://github.com/Yelp/detect-secrets): blocks new secrets against a baseline.
- [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning): free for public repos.

## Decision

Scan with gitleaks in pre-commit and in CI.

gitleaks over GitHub scanning alone because it can stop a secret before it is committed. Over detect-secrets because CI scans the full history and a new repo needs no baseline. Over TruffleHog because blocking any candidate matters more here than verifying it. GitHub scanning can complement it.

## Consequences

Slightly slower commits.
