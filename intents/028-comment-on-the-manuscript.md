---
status: pending
updated: 2026-12-03
owner: ""
area: collab
---

# Comment on the manuscript

## Goal
Add anchored comment threads in v1, so that imported comments (Google Docs, Word), AI critique and later beta-reader comments all land in one place. This is step 1 of "editing integrated into the platform".

## Scope
**In scope:**

- A comments document per work. Anchors are CRDT cursors into the chapter text, rendered as decorations.
- Threads with replies.
- Authors can be the user, an external name (for example "Editor (Word)") or "Assistant".
- Timestamps and resolved state.
- A margin list on Mac and a sheet on iPhone, with a per-chapter list.
- Comment support in the import committer (intent 010) and the archive (intent 012).

**Out of scope:**

suggestions (intent 053); other people commenting (intent 050, intent 051).

## Acceptance criteria
- [ ] A comment survives edits around its range and a sync merge.
- [ ] Deleting all of the anchored text marks the comment as orphaned and keeps it.
- [ ] Reply, resolve and reopen work.
- [ ] An imported fixture with comments commits with correct anchors.
- [ ] Comments work offline.
- [ ] The ChapterDoc contains no comment data.

## Notes
- Comments are not marks (rejecting client L1's comment mark). Reason: commenters never need write access to the manuscript.
- Tier: core.
- Depends on: intent 007, intent 009, intent 010.
- Research (reports in `docs/research/`): client L1; data L1 (comments document), D8; interop D9.1, §2 item 6; ai §2.3; product D31.
