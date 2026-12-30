## ADDED Requirements

### Requirement: Protected local dashboard
The protected workspace SHALL require a full session for saved reviews and receipts.

#### Scenario: Only the password has been verified
- **WHEN** the user requests a receipt before completing the second factor
- **THEN** the server denies access without returning review data

### Requirement: Recovery code replacement
The server SHALL require a full session, password, explicit confirmation and a fresh authenticator code to replace recovery codes.

#### Scenario: Replacement succeeds
- **WHEN** all evidence is valid
- **THEN** return eight new single-use codes once, invalidate the previous set and revoke prior sessions

#### Scenario: Replacement fails
- **WHEN** writing new hashes fails
- **THEN** the previous codes remain valid and the user can retry
