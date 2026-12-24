# Banking practices behind the Week 2 tests

[Week 2](README.md) · [Security checks](Paul/Test-Cases.md)

The sources below describe different settings. A payment alert concerns a transaction. Our decision concerns a proposed model release. The connection between the two is a design choice. None of these sources establishes that a particular bank uses our approval algorithm.

## Include in the local demo

| Source and scope | What it supports | Our proposed test |
| --- | --- | --- |
| [Federal Reserve, OCC and FDIC · SR 26-2, sections VI–VII](https://www.federalreserve.gov/supervisionreg/srletters/sr2602a1.pdf) | Documentation and validation of vendor products, including situations where proprietary details are unavailable | T02, T03, T04 · record versions, preserve reasons and distinguish a failed comparison from an unavailable one |
| [Bank of America · Account alerts](https://info.bankofamerica.com/en/digital-banking/alerts) | A bank alerts customers to unusual activity. A flag can prompt a person to act. | T11 · show the impact on legitimate cases alongside fraud caught. The demo sends no customer alerts. |
| [Stripe Radar · Reviews](https://docs.stripe.com/radar/reviews) | A payment processor supports targeted human review of selected payments. | T10, T11 · tell the reviewer which count increased and what to investigate. A team queue is optional later. |
| [OWASP · Logging Cheat Sheet, Data to exclude](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Sensitive data such as tokens and payment details needs special handling in logs. | S02 · use a short list of allowed log fields and inspect error paths for synthetic markers |
| [W3C · Status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) | Assistive technology should be able to identify status changes without requiring focus to move. | S04 · announce the current decision and reason after switching scenarios |

[SR 26-2 applicability](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) describes the guidance as most relevant to Federal Reserve-regulated banking organizations above $30 billion in assets. The proposal makes no certification or legal-compliance claim.

## Evaluate before any shared pilot

1. **Reviewer access.** [FFIEC authentication guidance](https://www.ffiec.gov/sites/default/files/media/press-releases/2021/authentication-and-access-to-financial-institution-services-and-systems.pdf) discusses risk-based authentication for employees, third parties and other users. Assess layered controls including MFA before granting remote access. Test that an unauthenticated visitor cannot retrieve a report.
2. **Report permissions.** [OWASP authorization guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) supports checking access on each request. With two synthetic reviewer accounts, verify that an unassigned reviewer receives no report or case details, even when requesting a saved report directly.
3. **Accountability.** As a product proposal, preserve the original automated recommendation separately from a human disposition. Require a reason, reviewer reference and time for a manual decision. Test that a later decision never overwrites the original reason.

These are future acceptance checks. The single-user prototype has no authenticated banking users, production records or live payment integration.
