---
status: pending
updated: 2026-12-03
owner: ""
area: versions
---

# Browse, compare and restore chapter versions

## Goal
Let the author browse automatic checkpoints and named versions of a chapter, compare any of them with the current text, and restore safely. History comes from the CRDT, so restoring never discards anything.

## Scope
**In scope:**

- Checkpoints: CRDT heads plus time and word count, taken hourly while editing and at the end of each session.
- "Mark this version" for named versions, stored in the work document so they sync.
- A history panel, opened with ⌥⌘H or File ▸ Revert To ▸ Browse History.
- Read-only preview.
- Inline compare, with deletions struck through and additions highlighted.
- Restore as a new change, after an automatic checkpoint.
- Copy text.

**Out of scope:**

whole-manuscript drafts (intent 048); diffs of notes (intent 085).

## Acceptance criteria
- [ ] Two hours of editing produce at least 2 automatic checkpoints.
- [ ] Named versions are listed by name on both devices.
- [ ] Compare shows additions and deletions inline.
- [ ] Restore can be undone through the pre-restore checkpoint.
- [ ] A checkpoint from months back opens read-only.

## Notes
- No separate revision-snapshot table (dropping client F6 and F8). Reason: the CRDT keeps full history.
- History is never pruned.
- Tier: core.
- Depends on: intent 007, intent 009.
- Research (reports in `docs/research/`): product P23, D28; data C2 (chapter part), D5; client F8.
