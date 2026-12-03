---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Critique a chapter with anchored comments

## Goal
On request, review a chapter the way an editor or beta reader would. The output is anchored comments from "Assistant" in the intent 028 comments UI, never rewritten prose.

## Scope
**In scope:**

- A focus picker.
- A pre-flight allowance estimate.
- Streamed comments, each with a category and severity:
  - pacing;
  - clarity;
  - continuity against the world and the chapter summaries;
  - show vs tell;
  - voice;
  - proofreading.
- Continuity links to the conflicting entry or chapter.
- Optional proofreading fixes. Accepting one inserts `ai`-origin characters. A setting turns fixes off.
- Dismiss and resolve.

**Out of scope:**

the whole-manuscript deep read (intent 064); rewrite or "improve" actions; automatic critique.

## Acceptance criteria
- [ ] Every comment anchors to a valid range and has a category and severity.
- [ ] With fixes off, the schema allows no replacement text.
- [ ] AI comments carry machine-readable AI marking.
- [ ] A seeded continuity error (an eye colour that contradicts the entry) is flagged.
- [ ] A 5,000-word chapter costs under $0.02 and starts streaming within 4 s (target).

## Notes
no extra decisions beyond `docs/architecture.md`.
- AI comments and any accepted AI-origin fixes need machine-readable marking from launch (EU AI Act Article 50(2)). The `ai` origin record is the source, and the legal review (intent 042) settles the form.
- Tier: core.
- Depends on: intent 044, intent 028.
- Research (reports in `docs/research/`): ai AI-09, D12, §2.3.
