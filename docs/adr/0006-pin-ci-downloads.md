# 0006. Pin GitHub Actions and verify the gitleaks download

## Status

Accepted

## Date

2026-12-02

## Context

CI runs third-party actions and downloads a gitleaks release.

## Options considered

Tags versus hashes was weighed at the time ([PR #6](https://github.com/danradic/kyb-agent/pull/6)). The other two were reviewed retrospectively on 2026-12-05.

- Pin actions to version tags.
- A dependency lockfile for workflows, which [GitHub recommends](https://docs.github.com/en/actions/reference/security/secure-use).
- Trust the gitleaks download unchecked.

## Decision

Pin actions to commit hashes and check the gitleaks archive against its SHA-256.

SHAs over tags because a tag can be moved to different code, and a commit hash cannot.

Retrospective comparison (2026-12-05): a lockfile is stronger, as it also covers transitive actions, but it has not been adopted yet. A checksum over an unchecked download so a changed archive fails the build.

## Consequences

The gitleaks checksum must be updated with its version, and Dependabot does not track either value. GitHub raises no Dependabot vulnerability alerts for actions pinned to hashes. A workflow lockfile is worth revisiting.
