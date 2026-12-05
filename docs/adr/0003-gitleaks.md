# 0003. gitleaks in pre-commit and CI

## Status

Accepted

## Date

2026-11-30

## Context

The repo is public, and secrets must never land in history. In CI, the gitleaks GitHub Action was replaced with the command line tool because its push scan failed on a root commit (commit b7c71bc).

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [TruffleHog](https://github.com/trufflesecurity/trufflehog): also verifies whether found secrets are live.
- [detect-secrets](https://github.com/Yelp/detect-secrets): blocks new secrets against a baseline.
- [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning): free for public repos.

## Decision

Scan with gitleaks in pre-commit and in CI.

Retrospective comparison (2026-12-05): gitleaks over GitHub scanning alone because it runs before a commit and in our own CI. GitHub secret scanning and push protection are also enabled on this repo and complement it. Over detect-secrets because CI scans the full history and a new repo needs no baseline. TruffleHog could also do this job; on review, its verification is not needed here.

## Consequences

Slightly slower commits.
