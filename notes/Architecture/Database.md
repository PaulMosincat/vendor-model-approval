# Choosing a database for review history

**Recommendation for the local MVP · SQLite.** Keep Week 6 focused on connecting real scoring. Add a database when the reviewer needs to look up a past decision after restarting Flask. The current JSON examples should remain test fixtures.

| Option | Free use | When to choose it |
| --- | --- | --- |
| SQLite | [Public domain](https://www.sqlite.org/copyright.html). Python’s [sqlite3](https://docs.python.org/3/library/sqlite3.html) works with a local file and needs no database account or separate server. | Best fit for one local Flask instance. [One writer at a time](https://www.sqlite.org/whentouse.html) is reasonable for short review saves. |
| PostgreSQL | [No software license fee](https://www.postgresql.org/about/licence/). A hosted service can charge separately. | Prefer a shared server when several reviewers must see the same history or concurrent writes become frequent. |
| Supabase Free (hosted PostgreSQL) | [Free tier](https://supabase.com/kb/faqs/platform/free-postgres-for-side-projects) includes 500 MB per project. [Inactive projects can pause](https://supabase.com/docs/guides/platform/free-project-pausing). | First hosted option to trial when Paul and Mustafa need the same saved decisions across devices. Keep SQLite for offline demos. |
| MongoDB Atlas Free | [Free cluster limits](https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/) include 0.5 GB of storage. Requires a cloud account and network access. | A candidate if flexible document structures and shared cloud access become priorities. Our fixed decision fields and offline demo do not require a hosted document store. |

## Proposed first implementation

Keep storage behind two server functions, `save_review(record)` and `get_review(run_id)`. Write a finished decision once. Let the UI and report retrieve the same record. A new run creates a new UUID even for the same batch.

| Stored group | Fields and constraints |
| --- | --- |
| Identity | Unique run UUID, UTC completion time, schema version, synthetic flag, review name and batch ID |
| Verification | Current, requested and reported versions, simulation mode and status |
| Policy and decision | Bank limit, evaluation status, recommendation, controlled reason and next action |
| Optional metrics | One row per evaluated run with four nonnegative integers for current and updated misses and false alarms. No metrics row when evaluation is skipped. |

Use a transaction for the decision and optional metrics. Reject a conflicting duplicate UUID. Keep raw cases, labels, scores, predictions, keys and credentials out of this history. Keep the file outside the shared repository and Obsidian vault. Each laptop has its own history. A local database alone provides no tamper-proof audit guarantee.

## Acceptance checks before adoption

1. Save an evaluated run, restart Flask and confirm its report still matches the original decision.
2. Save a wrong-version block and an incomplete review. Neither may contain metrics after retrieval or export.
3. Save an explicit zero bank limit and a missing limit. Verify they remain distinct.
4. Simulate a failed metrics write. Verify that no partial record remains and the UI does not claim the report was saved.
5. Confirm whether the team needs shared history before choosing hosting. Revisit access control, retention, backup and recovery before any real-data pilot.

**Status** · Proposal for team review. No database service, billing account or migration is configured by this document.

## When to trial Supabase

Start only when shared history is needed. Use synthetic summaries and keep database access in Flask. Before switching, save a decision on one device, reopen it on another authorized device, confirm an unrelated reviewer cannot read it, and repeat the mismatch case. No scores should be stored for a failed check. Simulate an unavailable database and verify that the UI never claims an unsaved decision was saved. Keep the local demo independent of the network.
