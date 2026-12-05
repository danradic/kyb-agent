# Glossary

The project's shared language. Use these terms in docs and code. "Planned" means not built. Project definitions describe how this repo uses a word; they are not legal definitions, and nothing here is legal advice.

| Term | Definition | Not to be confused with | Code |
|---|---|---|---|
| KYB (Know Your Business) | Checking who a business is before and while dealing with it. A common industry term; the related UK legal duty is [customer due diligence][cdd]. | The onboarding decision itself. | None |
| Company | Here, a company as recorded by a registry. UK law [defines it][ca1] as one formed and registered under the Companies Act 2006, including existing companies registered under certain earlier laws. | Any business: sole traders and many partnerships are not companies. | `Company` |
| Company number | The registry's identifier for a company ([required in due diligence][cdd]). The client accepts 8 letters or digits, keeping leading zeros. | VAT or tax numbers. | `Company.number`, `company_number` |
| Registry | An official register of companies, and in code, read-only access to one. The first is [Companies House][ch]. | A sanctions list. A registry entry does not show a company is low risk. | `CompanyRegistry`, `CompaniesHouseRegistry` |
| Officer | A holder of an office in a company. In UK law this [includes a director, manager or secretary][officer]. | **Director:** one kind of officer. **Beneficial owner:** see below. | `Officer`, `OfficerList` |
| Beneficial owner | An individual who ultimately owns or controls a business, for companies including [more than 25% of shares or voting rights, or other control][bo]. Listed companies are treated differently. Planned: not modelled. | An officer. Companies House records [people with significant control][psc], a related register. | None |
| Source reference | The URL a fact was retrieved from and when (`retrieved_at`). | A link anyone can open: Companies House API URLs need a key. | `SourceRef` |
| Evidence | Facts gathered about a case, each with a source reference. | The model's own statements or conclusions. | No single type; `models.py` |
| Case | Planned. One company under review, from its company number to the analyst's decision. | The company itself. | None |
| Case status | Planned. Where a case stands on the way to a decision, such as in review. Set by code and analyst actions. See [case flow](design.md#case-flow). | Processing progress, a risk rating, or the company's registry status. | None |
| Processing progress | Planned. The step a case's processing has reached, and any error. | Case status. | None |
| Gap | Planned. Evidence a case needed but could not get, such as from a failed lookup. | A lookup that completed and found nothing. | None |
| Sanctions screening | Planned. Checking names connected to a case against sanctions lists such as the [UK Sanctions List][uksl]. | A registry lookup, or a full risk assessment. | None |
| Match | Planned. A screening result where details resemble a listed one. OFSI distinguishes a [name match from a target match][ofsi]: a name match alone does not show it is the same party. | Confirmation that the party is sanctioned. | None |
| Risk memo | Planned. A drafted, explainable assessment of a case that cites its evidence and policy. | A decision. | None |
| Analyst | Planned role. The human who reviews a case and approves or rejects it. | The model. | None |
| Approval gate | Planned. The step where an analyst must approve or reject before there is any decision. | A tool the model can call: it has none that approves or rejects. | None |
| Audit log | Planned. An append-only record of tool calls, sources and decisions. | Application logs, or the [legal record-keeping duty][reg40], which it does not claim to meet. | None |
| Eval | Planned. A repeatable test of model output, measured against [defined success criteria][evals]. | A unit test of deterministic code. | None |

## Naming mismatches

Noted, not yet changed.

- The company number is `Company.number` on one model and `company_number` on `OfficerList` and in `CompanyRegistry`.
- Docs also say "human" and "reviewer" for the analyst.
- "Evidence" appears in docs and the `models.py` docstring, but there is no `Evidence` type.
- Examples in the design doc mention a "director" and an "owner". The code has only `Officer`, and owners are not modelled.

[cdd]: https://www.legislation.gov.uk/uksi/2017/692/regulation/28
[ca1]: https://www.legislation.gov.uk/ukpga/2006/46/section/1
[ch]: https://www.gov.uk/government/organisations/companies-house/about
[officer]: https://www.legislation.gov.uk/ukpga/2006/46/section/1173
[bo]: https://www.legislation.gov.uk/uksi/2017/692/regulation/5
[psc]: https://www.gov.uk/guidance/people-with-significant-control-pscs
[uksl]: https://www.gov.uk/guidance/moving-to-a-single-list-for-uk-sanctions-designations-28-january-2026
[ofsi]: https://www.gov.uk/government/publications/financial-sanctions-general-guidance/uk-financial-sanctions-general-guidance
[reg40]: https://www.legislation.gov.uk/uksi/2017/692/regulation/40
[evals]: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
