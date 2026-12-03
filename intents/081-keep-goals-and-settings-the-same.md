---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Keep goals and settings the same on every device

## Goal
Make the author's goals, progress and writing preferences the same on every device. Words written on the iPhone must count towards the same day and week as words written on the Mac, and a font or dictionary change made on one device should not have to be made again on the other.

## Scope
**In scope:**

- Goal settings (intent 038): targets, deadline, planned writing days, rest days and pauses.
- Writing-day records: typed words and active minutes per device per day, merged so that words add up and overlapping minutes on two devices count once.
- Grace days and the weekly rhythm computed from the merged records, so every device shows the same ring.
- The project dictionary and "Add to project dictionary" words (intent 026), and per-occurrence "not a mention" choices (intent 022).
- Writing preferences: theme, font, line width and spacing, focus-mode options, autocomplete on or off, and name highlighting on or off.
- Device-shaped settings stay on the device: window layout, panel visibility and the backup folder (intent 013).
- A goal reminder (intent 039) is shown on one device per day, not on every device.

**Out of scope:**

The AI switches, which already live on the server (intent 042); notification permissions, which each device grants itself; sync itself (intent 015).

## Acceptance criteria
- [ ] 300 words typed on the Mac and 200 on the iPhone on the same day show as 500 on both devices after sync.
- [ ] Twenty minutes of writing on each device during the same twenty minutes counts as twenty active minutes, not forty.
- [ ] Changing the font on the Mac changes it on the iPhone after sync; resizing the Mac window does not affect the iPhone.
- [ ] A word added to the project dictionary on the iPhone is no longer flagged on the Mac.
- [ ] Signed out, every setting works on its own device as before.

## Notes
- Settings and writing-day records live in the per-user document (intent 007). Reason: no new sync path; the CRDT merges concurrent changes.
- Records are kept per device and summed when shown, never overwritten. Reason: two offline devices must never erase each other's words.
- Tier: core.
- Depends on: intent 015, intent 038, intent 026.
