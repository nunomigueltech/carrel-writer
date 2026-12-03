---
status: pending
updated: 2026-12-03
owner: ""
area: planning
---

# Carry unfinished to-dos forward and track open threads

## Goal
Reproduce the first user's habit of forwarding notes to the next chapter, with zero effort and no duplication. An unchecked to-do shows in every later chapter until it is done. Long-term setups move to a work-level Open threads list.

## Scope
**In scope:**

- A "From earlier chapters" group that shows each to-do's origin and a quiet age.
- Recording which chapter a to-do was done in.
- Per-item actions: Hold for later (makes it an open thread), Send to chapter…, Not needed.
- An Open threads list, with a count in the sidebar footer.
- Optional target chapters, with surfacing in that chapter when it opens.
- "Make to-do from selection" in chapter notes.

**Out of scope:**

carrying whole note blocks forward (a follow-up if the first user asks); the threads grid (intent 056).

## Acceptance criteria
- [ ] A to-do left unchecked in Ch 3 appears in Ch 4 to N.
- [ ] Checking it in Ch 6 removes it from Ch 7 onward, and Ch 3 shows "done in Ch 6".
- [ ] "Hold for later" moves it to Open threads.
- [ ] A thread targeted at Ch 10 surfaces when Ch 10 opens.
- [ ] No to-do is ever stored twice.

## Notes
- Ages are shown without red and without guilt wording (principle 6).
- Tier: core.
- Depends on: intent 018.
- Research (reports in `docs/research/`): product P07, D12; client C2 ("forward to next chapter").
