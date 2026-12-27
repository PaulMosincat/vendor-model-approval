# Merrowgate · Who needs this review?

**Positioning hypothesis** · Help a bank’s fraud team decide whether to accept a vendor model update. Show the change in missed fraud and false alarms, the bank rule behind the recommendation and a record the reviewer can reopen.

## Who to interview first

| Person | Decision they face | What to show |
| --- | --- | --- |
| Fraud strategy lead at a bank using a vendor model | Should I recommend this release or send it back? | Card payments. The update misses four cases against a limit of two. |
| Model validation analyst | Are the versions and cases comparable? | Domestic transfers with the wrong version, then Wire transfers with a missing baseline. |
| Head of model risk or fraud operations, a potential sponsor | Does this improve our existing review process? | Reopen the saved reason. Ask how they currently document exceptions and who signs off. |

Start with teams already testing third-party fraud updates. A live transaction processor, consumer fraud alert service or general compliance suite would solve different problems. Budget ownership and willingness to pay are unverified.

## SWOT and what it changes

| Factor | Evidence or hypothesis | Decision |
| --- | --- | --- |
| Strength | The [decision tests](../../tests/test_desk.py) distinguish a wrong version from a matching update with worse results. | Lead with a reproducible example and let visitors try it. |
| Weakness | Synthetic cases, local history, simulated version matching and no production integration limit what the team can conclude. | Offer an evaluation walkthrough. Make no claim of fraud savings, certified compliance or verified execution. |
| Opportunity | [Federal Reserve SR 26-2, vendor products discussion](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.pdf#page=13) discusses validation and ongoing assessment of third-party models. This supports the relevance of the problem, not demand for our product. | Ask teams to bring their existing review checklist, without customer data. Map its decision rules to the synthetic cases. |
| Threat | A bank may already use an internal test harness, spreadsheet or governance suite. [IBM’s evaluation tooling](https://www.ibm.com/new/announcements/ibm-named-a-leader-in-the-2025-idc-marketscape-worldwide-genai-model-evaluation) illustrates adjacent comparison capabilities in a different model category. | Test whether tracing a fraud-specific release decision adds value beyond existing reports. Avoid claims of uniqueness. |

## What we borrowed from the reference

[HaptE](https://www.hapte.ai/) leads with an operational problem, explains the workflow, then answers common questions. Merrowgate uses that sequence with its own example and an action a visitor can complete immediately. The [About page](../../templates/about.html) uses synthetic counts, not market statistics.

## Validate before expanding

Paul shows the page for 30 seconds without narration. Mustafa records answers without names or sensitive data. Aim for five interviews across at least two institutions. These are proposed checks, not completed research.

1. Who would use this, and at what point in a release?
2. Why did Card payments get blocked even though the version matched?
3. Walk us through your last update. What did you use, who approved it and what was hard to reconstruct?
4. Would you try a synthetic comparison alongside that process? Who would authorize a pilot?

Track role, current method, blocker and concrete next step. If fewer than four of five can explain the decision, revise the page. If no team agrees to a follow-up comparison, revisit the problem before adding features. Interest alone does not establish a sale.
