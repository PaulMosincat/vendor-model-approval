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

#### Scenario: Passing control
- **WHEN** verification passes and the complete candidate result equals the permitted maximum
- **THEN** show Approve with the baseline count, candidate count and limit

#### Scenario: Regression
- **WHEN** verification passes, the baseline misses zero and the candidate misses one against an example limit of zero on the same complete batch
- **THEN** show verification passed and Block together, explaining that one miss exceeds zero

#### Scenario: Missing comparison
- **WHEN** verification passes but the baseline, labels or limit are missing or case sets differ
- **THEN** show Review and name the missing or inconsistent evidence without approving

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
