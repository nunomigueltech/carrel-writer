---
status: pending
updated: 2026-12-03
owner: ""
area: planning
---

# Keep free notes that belong to no chapter

## Goal
Give the author a place for notes about the whole book that belong to no single chapter and no world entry: an outline, a theme, a list of open questions, a plan for the sequel. Without it these notes end up in the inbox or squeezed into a chapter.

## Scope
**In scope:**

- A "Notes" section in the work's sidebar, below the chapters, shown once the first note exists, with a "+" to add one.
- Each note is a rich-text document in the notes-mode editor, with no title field: the first line is the title.
- Tags on notes, and reordering by drag.
- Notes take links to entries (intent 025) like any other notes.
- Notes become a filing target for the ideas inbox (intent 035): "Add to a note".
- Delete with undo, through the trash (intent 007).
- Notes are included in the archive (intent 012) and the backup mirror (intent 013) as Markdown files.

**Out of scope:**

chapter notes (intent 018); world entries (intent 021); collected research (intent 077); folders or nesting; notes shared across works.

## Acceptance criteria
- [ ] A new work shows no Notes section until the author adds the first note.
- [ ] A note created on the Mac appears on the iPhone after sync, in the same order.
- [ ] An inbox idea can be filed into an existing note in one gesture, with the "from Inbox, <date>" stamp.
- [ ] Exporting everything (intent 012) and restoring it gives back every note with its tags and links.

## Notes
- No folders. Reason: tags and order are enough, and folders invite filing work; search (intent 079) finds the rest.
- Notes live in the work document. Reason: the work document already holds notes and to-dos (intent 007).
- Tier: core.
- Depends on: intent 018, intent 012.
