## ADDED Requirements

### Requirement: Save a completed review
The app SHALL store a unique, timestamped summary and show saved recommendations on the dashboard.

#### Scenario: Restart
- **WHEN** the user reopens history after restarting Flask
- **THEN** the original decision and reason remain available without another scoring run

#### Scenario: Verification fails
- **WHEN** a version fails verification
- **THEN** store the block without metrics or raw predictions

#### Scenario: Storage unavailable
- **WHEN** a write fails
- **THEN** report failure without claiming success
