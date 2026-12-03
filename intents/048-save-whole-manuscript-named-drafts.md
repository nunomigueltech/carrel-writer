---
status: pending
updated: 2026-12-03
owner: ""
area: versions
---

# Save whole-manuscript named drafts

## Goal
"Save as Draft 2" freezes the whole manuscript, including notes and to-dos, as a read-only draft that can be browsed and exported while writing continues.

## Scope
**In scope:**

- A draft stores the heads of every chapter document and of the work document, plus a label.
- List drafts and open them read-only.
- Export a draft through intent 011.
- Restore the whole book as new changes.

**Out of scope:**

branching and merging.

## Acceptance criteria
- [ ] After saving Draft 2 and then editing Ch 1, Draft 2 still shows the old Ch 1.
- [ ] A draft can be exported.
- [ ] Drafts appear on both devices.
- [ ] Restoring the whole book restores every chapter together and keeps the current text in history.

## Notes
- "Later", not "core" as data C2 proposed. Reason: chapter versions (intent 027) cover v1, and v1 stays light.
- Tier: later.
- Depends on: intent 027, intent 011.
- Research (reports in `docs/research/`): product P24, D29; data C2 (named drafts).
