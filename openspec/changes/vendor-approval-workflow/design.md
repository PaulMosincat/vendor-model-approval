# Design

## Context

The reviewer chooses a demo scenario in a local Flask app. Each run has a batch reference, expected and reported model versions, baseline and candidate predictions, synthetic labels and a bank rule.

## Goals / Non-Goals

Explain every recommendation. Keep scores out of failed responses. Exclude real records, vendor connections, cryptographic claims and deployment actions.

## Decisions

1. Compare version strings first on the server. A missing or different version stops the run. Send only the reason and safe metadata to the page and export.
2. Check evidence before counting misses. Missing labels, a missing limit or mismatched case sets require Review. Explain what to supply and rerun.
3. Compare misses and false alarms on the same cases. Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases.
4. Present verification, recommendation and reason as separate text. Use one decision record for the screen and report so they agree.

## Risks / Trade-offs

A vendor can report a matching string without running the requested model. Keep the simulation label visible throughout. Small synthetic batches illustrate rules but cannot establish real fraud detection performance. A recommendation never releases an update.
