---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Continue on another device

## Goal
When the author puts down the Mac and picks up the iPhone, the same chapter is open at the same place. Intent 017 restores the position on the same device; this carries it across her devices, so moving between them needs no thought.

## Scope
**In scope:**

- The last open work, chapter and caret are recorded per user and synced, stored as a CRDT cursor so the place survives edits made since.
- On launch, or on returning to the foreground, the app opens at the most recent place across all devices if that place is newer than this device's own.
- Apple Handoff between Mac and iPhone when they are near each other, opening the same chapter and caret.
- Never moving the view while the author is typing or has the app in front; the jump happens only on launch or return.
- A quiet one-line "Continued from your Mac" note on the first jump, which fades.

**Out of scope:**

Restoring the position on the same device (intent 017); seeing another person's cursor (the held real-time co-editing proposal); continuing on the e-reader (intent 071).

## Acceptance criteria
- [ ] Writing on the Mac, then opening the iPhone a minute later, opens the same chapter with the caret in the same sentence.
- [ ] If the author edited text above the caret on the Mac, the iPhone still opens at the same sentence.
- [ ] With both devices open, the iPhone never moves the view while it is in front.
- [ ] Handoff offers the open chapter on the other device, and accepting it opens there.
- [ ] Without sign-in, behaviour is exactly intent 017's per-device restore.

## Notes
- Only the place is synced, never text. Reason: it is a small record, and the documents already sync through intent 015.
- The place record lives in the per-user document (the one that holds the inbox, intent 007). Reason: no new sync path.
- Tier: core.
- Depends on: intent 015, intent 017.
