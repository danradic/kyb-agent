# 0009. No approval while a required check is incomplete

## Status

Accepted

## Date

2026-12-05

## Context

A case can reach review with gaps. [Regulation 31](https://www.legislation.gov.uk/uksi/2017/692/regulation/31) of the Money Laundering Regulations 2017 says that where a relevant person is unable to apply the required customer due diligence measures, it must not establish a business relationship.

## Options considered

- Block approval while a required check is incomplete, still allowing rejection or a request for more information.
- Let the analyst approve a case with gaps.

## Decision

Block approval. This was chosen over approval with gaps in light of regulation 31.

## Consequences

Which checks are required is still open, including whether sanctions screening is one; regulation 31 concerns customer due diligence measures. A failed lookup can hold up a case. This does not claim compliance with the regulations. Not built yet.
