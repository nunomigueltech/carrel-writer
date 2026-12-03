---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Find and replace across the book

## Goal
Let the author find any word or phrase and change it, in the current chapter or across the whole book, seeing every change before it happens. Renaming a world name everywhere is already intent 024; this covers all other text, such as a misused word, a changed spelling or a phrase she overuses.

## Scope
**In scope:**

- Find in the current chapter (⌘F on Mac, a find bar on iPhone), with matches highlighted as decorations and next and previous.
- Find and replace across the book: chapters, with an option to include chapter notes.
- Match case and whole word, both off by default.
- A preview grouped by chapter, with a snippet per match, where each match can be unticked.
- Replace one, or replace all ticked matches.
- Replace all is one undo step, preceded by a checkpoint (intent 027) in every changed chapter.
- The preview-and-undo part is shared with intent 024's "rename everywhere": whichever of the two is built first builds it, and the other reuses it.

**Out of scope:**

Renaming a world entry and its mentions (intent 024); searching notes, entries, ideas and research for reading rather than replacing (intent 079); regular expressions.

## Acceptance criteria
- [ ] Replacing a word that appears 400 times across 30 chapters shows all 400 in the preview and changes only the ticked ones.
- [ ] One undo restores every chapter changed by a replace all, on the device where it was done.
- [ ] Whole word off finds "rain" inside "rainfall"; whole word on does not.
- [ ] Matches inside dialogue, italics and footnotes are found and replaced without losing their formatting.
- [ ] Replacement text is recorded as typed by the author, with no `origin` mark.

## Notes
- No regular expressions. Reason: the surface stays simple; a writer's find needs case and whole word only.
- Matching follows intent 022's normalisation of apostrophes and diacritics, so "it's" with a straight or curly apostrophe is found the same way.
- Find reads the ChapterDoc cache (intent 007); replace writes through each chapter's CRDT document.
- Tier: core.
- Depends on: intent 009, intent 027.
