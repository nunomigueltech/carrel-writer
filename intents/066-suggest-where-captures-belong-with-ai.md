---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Suggest where captures belong with AI

## Goal
When AI is on, suggest up to 3 destinations for each inbox capture, each with a reason. The author accepts with one tap.

## Scope
**In scope:**

- A `route-capture` call with chapter titles, the digest and the capture text.
- Accept, choose another, or dismiss.
- An optional auto-file for very confident suggestions, off by default.

**Out of scope:**

rewriting or summarising captures; on-device classification.

## Acceptance criteria
- [ ] On a 20-capture set, the top suggestion matches the author's choice at least 70% of the time (target).
- [ ] Nothing is filed without a tap unless auto-file is on.
- [ ] 60 captures cost under $0.05.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 035, intent 037, intent 044.
- Research (reports in `docs/research/`): ai AI-14, D15.
