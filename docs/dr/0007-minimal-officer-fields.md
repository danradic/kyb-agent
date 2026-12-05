# 0007. Keep only identifying and appointment fields for officers

## Status

Accepted

## Date

2026-12-02

## Context

Officer data is personal data.

## Options considered

Reviewed retrospectively on 2026-12-05; these were not recorded as weighed at the time.

- Keep every field in the response.
- Keep the raw response alongside the model.

## Decision

An officer record holds only name, role, appointment and resignation dates, and source: what is needed to identify the appointment.

Retrospective comparison (2026-12-05): minimal fields over either because the data is personal, and UK GDPR [data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) limits it to what is necessary. The field list may grow if screening shows it needs more.

## Consequences

Other fields in the registry response are not available to later steps. Without fields such as date of birth or nationality, screening will find it harder to tell a name match from a target match.
