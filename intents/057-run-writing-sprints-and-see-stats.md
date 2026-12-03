---
status: pending
updated: 2026-12-03
owner: ""
area: goals
---

# Run writing sprints and see stats

## Goal
Offer optional timed sprints as an active form of time goals, and a history of writing with no judgement attached.

## Scope
**In scope:**

- Sprints of 15, 25 or 45 minutes, with a Live Activity on iPhone. macOS 26 shows a paired iPhone's Live Activity in the Mac menu bar when that iPhone is nearby. A sprint started on the Mac shows its timer in intent 036's menu bar extra.
- An end-of-sprint summary.
- Sprint minutes count as active minutes.
- Stats:
  - a calendar heatmap of writing days, telling rest days apart by shape;
  - words per day and per week;
  - per-chapter totals;
  - lifetime writing days;
  - CSV export.

**Out of scope:**

group sprints; comparisons with other writers.

## Acceptance criteria
- [ ] A sprint survives locking the phone and shows a countdown on the Lock Screen.
- [ ] The summary shows words and minutes.
- [ ] The heatmap distinguishes rest days by shape, not only colour.
- [ ] CSV export works.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 038.
- Research (reports in `docs/research/`): product P21, P22, D26.
