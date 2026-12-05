# 0001. UK Companies House as the first company registry

## Status

Accepted

## Date

2026-12-02

## Context

The assistant needs registry evidence about a company and its officers.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- [OpenCorporates](https://opencorporates.com/pricing/): many registries; API sold in paid plans.
- [GLEIF API](https://www.gleif.org/en/lei-data/gleif-api): data on entities with an LEI.
- [Companies House bulk snapshot](https://download.companieshouse.gov.uk/en_output.html): free, monthly, basic data on live companies.

## Decision

Use the Companies House Public Data API first. It is a public register with officer data and stated reuse terms.

Retrospective comparison (2026-12-05): The API over OpenCorporates because its API plans are paid (it offers free access to some public-benefit users), over GLEIF because its data is about entities with an LEI, and over the bulk snapshot because that is a monthly file of basic company data, with no officer data described.

## Consequences

Needs an API key. UK only. Officer data is personal data.
