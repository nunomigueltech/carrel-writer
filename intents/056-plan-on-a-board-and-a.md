---
status: pending
updated: 2026-12-03
owner: ""
area: planning
---

# Plan on a board and a threads grid

## Goal
Add two planning views built from data the author already has, for "storylines and plot beats". The board shows chapters as cards. The threads grid shows chapters against entries tagged `thread`.

## Scope
**In scope:**

- A board on Mac and iPhone: cards with synopsis and status, drag to reorder.
- A threads grid on Mac (read-only on iPhone). Cells fill from mentions or from thread chips added to a chapter.

**Out of scope:**

a timeline; beat templates; any required data entry.

## Acceptance criteria
- [ ] Reordering on the board reorders the sidebar.
- [ ] A cell fills when a chapter mentions a thread entry.
- [ ] Neither view needs any data entry to render.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 018, intent 022, intent 025.
- Research (reports in `docs/research/`): product P28, D9, D18.
