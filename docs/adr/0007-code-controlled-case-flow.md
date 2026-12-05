# 0007. Code controls the order of the case flow

## Status

Accepted

## Date

2026-12-05

## Context

The design showed an agent loop calling the registry, sanctions screening and policy retrieval. The case flow needed to say what decides which steps run.

## Options considered

- Code controls the order of steps, with a bounded, read-only agent step to follow up gaps.
- An agent loop in charge of everything.

## Decision

Code controls the order. It was chosen over an agent loop in charge of everything because required checks cannot be skipped by a model, and the flow is easier to test and audit.

## Consequences

A new kind of check needs a code change. Tool calling is limited to the follow-up step. None of the flow is built yet.
