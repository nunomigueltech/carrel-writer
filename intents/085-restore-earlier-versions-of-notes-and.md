---
status: pending
updated: 2026-12-03
owner: ""
area: versions
---

# Restore earlier versions of notes and entries

## Goal
Give notes and world entries the same safety as chapters: the author can see earlier versions of a note or an entry, compare one with today's text and bring it back. Notes and entries are where her world and plans live, and losing a paragraph of them hurts as much as losing prose.

## Scope
**In scope:**

- "Browse history" on a chapter's notes (intent 018), a book note (intent 074) and a world entry (intent 021).
- Versions come from CRDT history: the same checkpoints as intent 027, filtered to times when that note or entry changed.
- Read-only preview and inline compare with the current text, reusing intent 027's view.
- Restore as a new change, touching only that note or entry, after an automatic checkpoint.
- Copy text from an old version.

**Out of scope:**

Chapter versions (intent 027); whole-book drafts (intent 048); bringing back deleted notes and entries (intent 086); history of to-dos and tags.

## Acceptance criteria
- [ ] An entry body edited on three days shows three earlier versions, and comparing one shows the differences inline.
- [ ] Restoring an old version of one entry leaves every other entry in the World unchanged.
- [ ] A restore can itself be undone by restoring the version taken just before it.
- [ ] Notes history works offline and shows the same versions on Mac and iPhone after sync.

## Notes
- Notes and entries share documents (the work document and the World document), so restore must write only the chosen field. Reason: restoring the whole document would undo unrelated edits.
- History is never pruned (intent 027).
- Tier: later.
- Depends on: intent 027, intent 018, intent 021.
