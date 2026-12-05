# 0004. Call the LLM through the provider's own SDK

## Status

Accepted

## Date

2026-12-02

## Context

The project will call a language model. The provider is not yet chosen.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview): agent orchestration with persistence and human-in-the-loop.
- [LiteLLM](https://docs.litellm.ai/): one call format across many providers.

## Decision

Use the provider's own SDK. It means few dependencies, and prompts and tool calls stay visible for audit.

The provider SDK over LangGraph and LiteLLM because each adds a dependency and a layer between the code and what is sent to the model.

## Consequences

We write the agent loop. Changing provider means a new adapter.
