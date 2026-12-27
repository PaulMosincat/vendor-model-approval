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

### Requirement: Explain review outcomes
The app SHALL provide an About page and accessible guidance on each review surface.

#### Scenario: First visit
- **WHEN** a visitor opens About from primary navigation
- **THEN** explain the problem, version check, policy and human decision, and offer a case without running it

#### Scenario: Presenting a synthetic case
- **WHEN** a visitor opens an existing synthetic run
- **THEN** preserve its data source and verification method even when presenting it

#### Scenario: Evaluate the product before starting a review
- **WHEN** a bank fraud or model risk lead opens About
- **THEN** identify the intended reviewer, show a labeled synthetic comparison consistent with the running example, disclose the limits of verification and link to cases without saving a run

#### Scenario: Follow a card payment update
- **WHEN** a visitor reaches the example without opening any controls
- **THEN** show one current miss and four proposed misses against a limit of two, explain the block and keep history unchanged until a review runs

#### Scenario: Demonstrate a saved local review
- **WHEN** a reviewer opens a saved run and downloads its receipt
- **THEN** read the original SQLite decision without scoring again, exclude unavailable counts and return 404 for unknown IDs

#### Scenario: Explore the people and the payment example
- **WHEN** a visitor opens About or Founders
- **THEN** expose the founders' roles, a labeled comparison and a path to the review without saving data or advertising SQLite on Pages
