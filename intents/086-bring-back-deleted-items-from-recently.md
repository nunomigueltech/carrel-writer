---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Bring back deleted items from Recently Deleted

## Goal
Anything the author deletes waits 30 days in Recently Deleted, where she can find it and bring it back. Intent 007 keeps deleted items in a trash, but nothing lets her see or use it.

## Scope
**In scope:**

- A "Recently Deleted" row at the bottom of the library on iPhone and the sidebar on Mac, shown only when something is in it.
- Every deletable thing: works, chapters, chapter notes, book notes, entries, ideas, voice notes and research items.
- Each item shows its name, where it was, and the days left.
- Restore puts it back where it was; if that place is gone too, the item goes to the end of the work, or into the inbox for ideas.
- "Delete now" for one item and "Empty", each with one confirmation.
- Deleting on one device shows the item in Recently Deleted on the others, and restoring on one restores everywhere.

**Out of scope:**

The 30-day purge itself (intent 007); removing files after purge (intent 016); earlier versions of existing items (intent 027, intent 085).

## Acceptance criteria
- [ ] A chapter deleted on the Mac appears in Recently Deleted on the iPhone after sync, and restoring it on the iPhone brings it back on both, in its old position.
- [ ] A restored chapter has its notes, to-dos, comments and history.
- [ ] An item shows the right number of days left and is gone after 30 days.
- [ ] The Recently Deleted row is not shown when nothing is in it.

## Notes
- No confirmation when deleting, only when deleting for good. Reason: deletion is reversible for 30 days, so asking first adds friction for nothing.
- Tier: core.
- Depends on: intent 007, intent 009, intent 015.
