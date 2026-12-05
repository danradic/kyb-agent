# 0006. Pin GitHub Actions and verify the gitleaks download

## Status

Accepted

## Date

2026-12-02

## Context

CI runs third-party actions and downloads a gitleaks release.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- Pin actions to version tags.
- A dependency lockfile for workflows, which [GitHub recommends](https://docs.github.com/en/actions/reference/security/secure-use), with commit SHAs where that is not possible.
- Trust the gitleaks download unchecked.

## Decision

Pin actions to commit hashes and check the gitleaks archive against its SHA-256.

SHAs over tags because a tag can be moved or deleted. SHA pinning over a lockfile as it needs only the workflow files; the lockfile is worth revisiting. A checksum so a changed archive fails the build.

## Consequences

The gitleaks checksum must be updated with its version.
