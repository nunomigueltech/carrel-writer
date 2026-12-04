---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Split, merge and move scenes between chapters

## Goal
Let the author reshape the book without copying and pasting: split a chapter at a scene break, join two chapters, and move a scene into another chapter. Writers restructure often, and doing it by hand risks losing comments, history and the record of where text came from.

## Scope
**In scope:**

- "Split chapter here" at a scene break or at the caret. The text after the split becomes a new chapter directly below, and its title defaults to the scene break's title if it has one.
- "Join with next chapter", which inserts a scene break at the seam.
- Moving a scene (the text between two scene breaks) to another chapter by dragging its sidebar sub-row (intent 009) on Mac, and with "Move scene to…" on iPhone.
- Moved text keeps its `origin` marks (intent 008) and its comments (intent 028), which are re-anchored in the new chapter.
- Chapter notes and to-dos stay with the chapter they belong to. On a join, the second chapter's notes and to-dos are appended to the first.
- A checkpoint (intent 027) in every affected chapter before the change, and one undo step for the whole operation.

**Out of scope:**

Scene objects (there are none; titled scene breaks stand in for them); moving text between works; find and replace (intent 073); whole-book drafts (intent 048).

## Acceptance criteria
- [ ] Splitting a 10,000-word chapter at its third scene break gives two chapters whose text, comments and `origin` marks equal the original.
- [ ] Joining two chapters and then splitting at the same seam gives back the two original chapters' text.
- [ ] Moving a scene to another chapter keeps every comment attached to the same words.
- [ ] One undo reverses a split, a join or a move, and both chapters' history panels show a checkpoint from just before it.
- [ ] A move made offline on the Mac and an edit made on the iPhone to the same scene both survive after sync, with no words lost.

## Notes
- A move between chapters is a delete in one chapter document and an insert in another, not a CRDT move. Reason: each chapter is its own document. Take the checkpoints first so nothing is ever unrecoverable.
- If the iPhone edited the scene while the Mac moved it, the edit lands in the old chapter's history and is shown by intent 027's compare. Record what the CRDT actually does here before building the UI.
- The sidebar shows no confirmation dialog for a move; undo is the safety net. Reason: no forms, and the action is reversible.
- Tier: later.
- Depends on: intent 009, intent 027, intent 028.
