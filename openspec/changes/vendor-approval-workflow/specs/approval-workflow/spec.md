# Spec Delta

## Purpose

Help a bank reviewer distinguish a version mismatch from a failed fraud rule.

## ADDED Requirements

### Requirement: Check the version before evaluation

The app SHALL use synthetic cases only and label its exact version comparison **Simulated verification**. Both version identifiers MUST be present.

#### Scenario: Wrong version
- **WHEN** the reviewer requests fraud-v2 and the response reports fraud-v1 or omits the version
- **THEN** show Block, identify the mismatch, skip threshold evaluation and omit scores from the response, HTML and export

### Requirement: Decide from comparable evidence

After a match the app SHALL compare both models on identical labeled cases and apply the bank's maximum missed count to the candidate only when evidence is complete.

With complete evidence the system SHALL block an update exceeding the bank limit first. Otherwise it SHALL require manual Review if the candidate has more misses or more false alarms than the baseline on the same batch. It SHALL identify the increased counts. It SHALL approve only if neither count increases.

#### Scenario: T10 increased misses within the limit
- **WHEN** baseline misses one and update misses two with a limit of two and unchanged false alarms
- **THEN** recommend Review because misses increased

#### Scenario: T11 increased false alarms
- **WHEN** misses decrease from two to zero within a limit of one but false alarms increase from one to three
- **THEN** recommend Review because false alarms increased

#### Scenario: Block takes precedence
- **WHEN** misses exceed the limit and false alarms also increase
- **THEN** recommend Block because the missed-fraud limit was exceeded

#### Scenario: Passing control
- **WHEN** verification passes and the complete candidate result equals the permitted maximum and neither count increased
- **THEN** show Approve with the baseline count, candidate count and limit

#### Scenario: Regression
- **WHEN** verification passes, the baseline misses zero and the candidate misses one against an example limit of zero on the same complete batch
- **THEN** show verification passed and Block together, explaining that one miss exceeds zero

#### Scenario: Missing comparison
- **WHEN** verification passes but the baseline, labels or limit are missing or case sets differ
- **THEN** show Review and name the missing or inconsistent evidence without approving

### Requirement: Preserve the bank’s comparison inputs

After version verification the system SHALL require unique IDs within each batch before comparing results. Only the bank SHALL set the limit. A vendor-supplied limit MUST be ignored.

#### Scenario: Duplicate prediction ID
- **WHEN** the reported version matches but two prediction rows share a case ID in one batch
- **THEN** reject the ambiguous batch, return Review without counts and request corrected evidence

#### Scenario: Vendor supplies a different limit
- **WHEN** the bank permits two misses, the vendor supplies 99 and the update misses four
- **THEN** retain the bank limit of two and Block the update

#### Scenario: Missing bank limit
- **WHEN** the version matches and only the vendor supplies a limit
- **THEN** return Review without counts and request the bank limit

### Requirement: Export the decision safely

The report SHALL include the batch reference, expected and reported versions, simulation label, verification outcome, threshold, result and reason. It MUST omit raw cases and individual scores.

#### Scenario: Skipped evaluation
- **WHEN** a reviewer exports a version mismatch
- **THEN** the report agrees with the screen and marks performance as unevaluated instead of recording zero misses

### Requirement: Accessible review

The interface SHALL target WCAG 2.2 AA with keyboard controls, visible focus, readable contrast and text status independent of color.

#### Scenario: Keyboard review
- **WHEN** a reviewer selects a case and exports the decision using only the keyboard
- **THEN** focus remains visible and a screen reader can announce the verification outcome, decision and reason

### Requirement: Local review setup

The Flask screen SHALL open with synthetic setup only, offer keyboard selection of the 12 Week 4 examples, and treat a completed example as a preview of a decision record. No live classifier or proof is implied.

#### Scenario: Start or change a review
- **WHEN** a reviewer selects a named example or reruns it
- **THEN** remove any previous decision immediately and accept only the latest response for the selected setup with a fresh run UUID

#### Scenario: Inspect a result
- **WHEN** the current request completes
- **THEN** focus the recommendation, label simulated verification separately, and omit comparison counts entirely for skipped evaluations

### Requirement: Calculated review evidence

The Flask service SHALL use the selected batch and scorecards for live synthetic comparisons. Demo fixtures may select fault inputs but SHALL NOT supply computed outcomes. The flag-all control remains a labeled test double.

#### Scenario: Same batch with changed input
- **WHEN** a synthetic feature changes the update prediction on SYN-01
- **THEN** the HTTP response reflects the new count without any change to the saved example

#### Scenario: Failed identity
- **WHEN** the returned version is missing or wrong
- **THEN** skip comparison and release rules and return Block without counts, rows or scores
