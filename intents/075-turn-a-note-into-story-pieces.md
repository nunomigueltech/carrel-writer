---
status: pending
updated: 2026-12-03
owner: ""
area: planning
---

# Turn a note into story pieces

## Goal
Let the author turn part of any note into a useful story piece in one gesture: a world entry, a to-do, an open thread or a new chapter. The piece links back to the note it came from, and the note links forward to the piece. This is how jotted notes become organized story material without copying or retyping.

## Scope
**In scope:**

- A "Make into…" action on a selection in any note: chapter notes (intent 018), book notes (intent 074), entry bodies (intent 021) and inbox items (intent 035).
- Targets:
  - a new world entry, with the first line as its name and the rest as its body;
  - a to-do in a chapter the author picks;
  - an open thread (intent 019);
  - a new chapter at the end of the work, or after a chosen chapter, with the selection as its chapter notes.
- The selection moves into the new piece and is replaced in the note by a link chip to it. One undo puts it back.
- The new piece shows a quiet "From <note name>" link back.
- On Mac, ⌘E and the context menu; on iPhone, the edit menu.

**Out of scope:**

Making a to-do from a selection in chapter notes (intent 019 already does this); adding selected prose text to the world (intent 024); filing a whole inbox item (intent 035); AI suggestions of where a piece belongs (intent 066).

## Acceptance criteria
- [ ] Selecting three lines in a book note and choosing "World entry" creates an entry named after the first line, with the other two lines as its body, and leaves a link chip in the note.
- [ ] Choosing "New chapter" from a chapter note creates a chapter in the chosen position whose chapter notes hold the selection.
- [ ] Each new piece shows a link back that opens the original note at the chip.
- [ ] One undo removes the new piece and restores the selected text in the note.
- [ ] The action works the same on Mac and iPhone and in all four kinds of note.

## Notes
- Move, not copy. Reason: no duplicates to keep in step, the same rule as intent 019's carry-forward.
- The notes schema (intent 003) has only an `entity_link` chip. Generalise it to a link to any object id (entry, to-do, thread, chapter), using intent 003's migration hook. Reason: one link kind, one picker.
- Moved text keeps its `origin` marks (intent 008).
- Tier: core.
- Depends on: intent 018, intent 019, intent 021, intent 025, intent 035, intent 074.
