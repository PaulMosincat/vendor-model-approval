## ADDED Requirements

### Requirement: Local two-factor access
Authenticated mode SHALL require independent keys, HTTPS and a full server ticket for workspace pages, APIs and account-owned history.

#### Scenario: Missing configuration
- **WHEN** a required secret is absent
- **THEN** startup fails without revealing secret values

#### Scenario: Password or invalid evidence
- **WHEN** a reviewer provides only a password, an invalid code or a consumed code
- **THEN** protected pages, previews and receipts remain inaccessible

#### Scenario: Confirmed enrollment
- **WHEN** a reviewer confirms local authenticator enrollment
- **THEN** eight recovery codes appear once and only their own reviews are accessible

#### Scenario: Recovery and logout
- **WHEN** a password challenge consumes an unused recovery code
- **THEN** older sessions end and reuse fails
- **AND** logout revokes access even through a saved review URL or copied cookie

#### Scenario: First account
- **WHEN** setup lacks the configured invitation or the workspace already has a reviewer
- **THEN** enrollment fails and no access is granted

### Requirement: Recovery code replacement
The server SHALL require a full session, password, explicit confirmation and a fresh authenticator code to replace recovery codes.

#### Scenario: Replacement succeeds
- **WHEN** all evidence is valid
- **THEN** return eight new single-use codes once, invalidate the previous set and revoke prior sessions

#### Scenario: Replacement fails
- **WHEN** writing new hashes fails
- **THEN** the previous codes remain valid and the user can retry
