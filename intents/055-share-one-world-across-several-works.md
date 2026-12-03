---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Share one world across several works

## Goal
Let a series or a fandom share one World across several works. The data model has supported this since intent 007; this intent adds the UI.

## Scope
**In scope:**

- "Use the world from…" when creating a work.
- Moving a work to another World.
- Listing which works use a World.
- When detaching, an offer to copy the entries the work mentions.

**Out of scope:**

including only some entries per book; sharing a World with other people.

## Acceptance criteria
- [ ] Two works sharing a World both highlight an entry created in either one.
- [ ] Detaching copies the mentioned entries when the author accepts.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 021.
- Research (reports in `docs/research/`): product P29, D10; product open Q4.
