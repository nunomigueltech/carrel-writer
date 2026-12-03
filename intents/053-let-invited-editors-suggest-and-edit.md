---
status: pending
updated: 2026-12-03
owner: ""
area: collab
---

# Let invited editors suggest and edit

## Goal
Make editing a first-class collaboration. A suggester's changes appear as insertions and deletions the author accepts or rejects, grouped into named review passes. An editor's direct changes merge through the CRDT and are attributed in history.

## Scope
**In scope:**

- Schema v2 with `insertion` and `deletion` marks (author, time, pass id), plus a migration.
- A suggest-mode transaction filter.
- Accept or reject, one at a time or all at once.
- Named review passes.
- Suggester and editor roles in RLS.
- An actor-to-user mapping.
- Attribution in the history view.
- Importing Google and Word suggestions as pending (upgrading intent 030 and intent 031).

**Out of scope:**

live cursors (the held real-time co-editing proposal).

## Acceptance criteria
- [ ] A suggester's edit shows as a suggestion that the author can accept or reject.
- [ ] Accept-all gives the expected text.
- [ ] Two users' offline edits merge.
- [ ] History shows who changed what.
- [ ] The owner can restore any checkpoint from before the edits.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 051, intent 027.
- Research (reports in `docs/research/`): client L2; data L3; product P34, D31; interop D9.3, §2 item 7.
