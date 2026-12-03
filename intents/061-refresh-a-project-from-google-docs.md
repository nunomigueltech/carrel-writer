---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Refresh a project from Google Docs

## Goal
During the transition, when the author still sometimes writes in Google Docs, re-fetch an imported document. Chapters are matched by tab id and the author reviews the changes. It is one-way only.

## Scope
**In scope:**

- "Check Google Doc for changes", re-picking if the token has expired.
- A per-chapter diff.
- Accept per chapter, which replaces the chapter after a intent 027 checkpoint.
- New tabs become new chapters after confirmation.

**Out of scope:**

write-back; background polling.

## Acceptance criteria
- [ ] An edit in tab 3 appears only in chapter 3.
- [ ] A new tab becomes a chapter after confirmation.
- [ ] Local edits are never overwritten without an explicit accept, and a checkpoint precedes every replacement.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 030, intent 027.
- Research (reports in `docs/research/`): interop L3, D1, D2.
