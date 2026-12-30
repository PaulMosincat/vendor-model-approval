# Protect the synthetic review workspace

## Why

A signed-out visitor must not read saved reviews. A reviewer who missed the one-time recovery display needs a safe way to replace the set.

## What Changes

- Offer a separate HTTPS entry point with first-account invitation, password and second factor. Preserve the public synthetic examples.
- Require a full session for reviews, history, receipts and security settings. Recheck password and fresh TOTP for replacement.
- Replace eight single-use hashes atomically and revoke prior sessions. Return the new set once, with no caching.

## Impact

The account store stays separate from synthetic decisions. This is a single-account local demo. Multi-user permissions and ownership migration are out of scope. See [verification](../../../notes/Development/Week-09/Mustafa/Security-settings.md).
