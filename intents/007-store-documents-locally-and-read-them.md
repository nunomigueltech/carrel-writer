---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Store documents locally and read them in Swift

## Goal
Build the on-device store. Automerge bytes are the truth. GRDB holds the bytes, a change log and derived indexes. A `ManuscriptStore` API that exposes no Automerge types serves the UI, and a Swift `ChapterReader` gives export, search, word count and backup code the ChapterDoc read model.

## Scope
**In scope:**

- The user-visible object model: World, Work, Part, Chapter, Note, To-do, Entry, Idea, Tag. Entries belong to a World, and each Work references one World.
- Document kinds: one per World, one per Work, one per chapter, and one inbox per user.
- UUIDv7 ids.
- Tables: `document` (bytes and heads), `document_change` (with a pending flag for sync), a derived `chapter_text` cache (ChapterDoc JSON, plain text, word count, schema version), and indexes for names and to-dos.
- Saving within 1 s, crash-safe.
- A 30-day trash with purge.
- Migrations.

**Out of scope:**

sync (intent 015); the history UI (intent 027); full-text search UI.

## Acceptance criteria
- [ ] Killing the process 1 s after a change loses nothing, checked by an automated test.
- [ ] All indexes and caches rebuild from document bytes alone.
- [ ] `ChapterReader` output equals the TypeScript ChapterDoc on every fixture.
- [ ] The trash restores a chapter, a note, an entry and an idea, and purges them after 30 days.
- [ ] Migrations from an empty database are tested in CI.
- [ ] The public API has no Automerge types.

## Notes
- GRDB, not SwiftData. Reason: maturity, migrations, Linux tests.
- History is never pruned; only storage is compacted.
- Default: the World is invisible, one per Work. Shared-world UI is intent 055.
- Tier: foundation.
- Depends on: intent 003, intent 004.
- Research (reports in `docs/research/`): client F6, D4; data F4, D3, D4, D5 (trash); product P01, D4, D10; interop §2 items 1–3, 9.
