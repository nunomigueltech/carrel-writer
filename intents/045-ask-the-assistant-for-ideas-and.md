---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Ask the assistant for ideas and questions

## Goal
The assistant returns structured cards about a selection, an entry or a chapter: questions, options, connections and contradictions. It never returns prose.

## Scope
**In scope:**

- An "Ask about this…" action.
- An Ideas sidebar, visible only with AI on.
- 4–6 templates.
- Cards that show their sources.
- Pin to chapter notes (as AI origin), dismiss and regenerate.
- "Start a world entry" from a card, with the body left empty.

**Out of scope:**

prose generation; chat history beyond one thread per card.

## Acceptance criteria
- [ ] Output is schema-validated cards of 2 sentences or fewer.
- [ ] There is no "write this" action anywhere.
- [ ] Each card shows its sources.
- [ ] A pinned card is stored with the `ai` origin.
- [ ] Median time to first card is under 2.5 s on Wi-Fi (target).

## Notes
- Default: the assistant never drafts prose (non-blocking owner question).
- Tier: core.
- Depends on: intent 044.
- Research (reports in `docs/research/`): ai AI-07, D8, §2.2.
