---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Apply AI rules in shared projects

## Goal
Make AI behave correctly in shared projects, so that an author's Human-only claim cannot be undermined by a collaborator's tools.

## Scope
**In scope:**

- The project setting is the ceiling and each person's own switch is the floor.
- AI notes are attributed as "AI, requested by <name>".
- AI layers are hidden from collaborators who have AI off.
- The owner can choose to see collaborators' AI notes (off by default).
- The authorship record counts every collaborator's AI use.

**Out of scope:**

collaboration itself (intent 050–intent 053).

## Acceptance criteria
- [ ] In a Human-only shared project, a collaborator with AI on sees no AI controls.
- [ ] A collaborator with AI off sees no AI note blocks.
- [ ] A collaborator's AI text appears in the owner's report, attributed to them.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 051, intent 042, intent 065.
- Research (reports in `docs/research/`): ai AI-16, D18.
