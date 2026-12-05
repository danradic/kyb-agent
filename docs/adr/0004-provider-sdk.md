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

Retrospective comparison (2026-12-05): The provider SDK over LangGraph because LangGraph adds an orchestration dependency whose persistence and human-in-the-loop features are not needed yet, although the approval gate may call for them. Over LiteLLM because it adds a layer between the code and the request sent to the model.

## Consequences

We write the agent loop. Changing provider means a new adapter.
