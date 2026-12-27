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

#### Scenario: Filter recommendations
- **WHEN** a reviewer selects a recommendation total
- **THEN** history shows only matching saved runs and allows returning to all runs

#### Scenario: Start a review from the dashboard
- **WHEN** the reviewer selects a queue shortcut
- **THEN** the review opens on that case without running it or changing history

#### Scenario: Prioritize the latest saved evidence
- **WHEN** a reviewer opens the dashboard
- **THEN** show the latest saved run or the latest matching run in filtered history, with separate simulated verification and recommendation, a reason and next action. Omit counts for failed checks. With no runs, offer a starting case without implying a result.
