---
name: review-pr
description: Independent review of one pull request against its requirements and this project's rules, by a fresh subagent. Report only.
argument-hint: "<PR number>"
disable-model-invocation: true
---

# Review pull request $ARGUMENTS

For code bugs, also suggest the built-in `/code-review`.

## 1. Start one fresh reviewer

Use a `general-purpose` subagent, never a fork. Give it:

- the PR number, base and branch
- the requirements, in the user's words, including later changes
- the checklist and report format below

Do not give it your reasoning or earlier review findings.

Tell it to report only: no edits, commits, pushes, GitHub comments or settings changes, and never read `.env`.

## 2. Checklist

- The requirements are met, with nothing unasked for.
- Claims match the code, git history, repo settings, other docs and the PR description.
- Cited sources support what they are cited for.
- No invented reasons or options. Anything added after the fact is labelled and dated.
- The invariants and public-repo rules in `CLAUDE.md` hold.
- Code changes have mocked tests that cover the behaviour.

Report only what would mislead a reader, break something or be wrong to publish. No style preferences.

## 3. Report format

- Each finding: blocking or non-blocking, file and line, evidence, fix.
- What was not checked.
- Verdict: merge or do not merge.

## 4. After the report

- Check each blocking finding yourself. Say which you confirmed.
- Propose fixes and wait for the user to decide.
- If blocking findings were fixed, run one more fresh review. No others unless the user asks.
- Never merge unless the user asks. The user's own read is still needed.
