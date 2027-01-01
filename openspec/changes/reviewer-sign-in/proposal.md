# Week 9 · Reviewer sign-in

## Why
The standalone two-factor service passes its tests while GET /reviews returns 200 anonymously in the current desk. Connect it to Flask for disposable local accounts. Keep static Pages and the existing single-user demo separate.

## What changes
- Paul owns account screens, keyboard flow, local QR, recovery and profile actions in templates and static assets. Codex covers these with local Impeccable for this integration.
- Mustafa’s auth_service.py supplies HTTPS, independent secrets, throttling, encrypted enrollment and server tickets. Codex integrates app.py, history.py and tests using a separate account store and private review files.
- Antigravity reviews both denial paths read-only. No deployment, legacy migration or registry work.

## Acceptance
Run the original authentication tests and integrated Flask tests for startup, password-only denial, invalid/replayed factors, single-use recovery, isolation and logout. Walk from About through account setup, a saved review and logout in Chrome, checking keyboard, narrow layout and axe. Run the existing review browser checks, strict OpenSpec validations, full pytest and a redacted secret scan. Hold for both owners.

## Integration with Mustafa’s security settings
Use one invitation-bound local reviewer per account store. Gate About, Founders and private assets too. Keep the existing per-account review directory and one shared HTTPS guard for both entry points. Use a single QR renderer and one account flow. Check denial before setup, all 12 previews, remaining code and session counts, fresh-factor replacement, rollback, session revocation and narrow-screen keyboard operation.
