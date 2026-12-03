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
- [ ] Median time to first card is under 2.5 s on Wi-Fi (target). This is reachable only with reasoning fully off, and that latency is unmeasured for most candidates, so it is a measurement in the intent 043 bake-off.

## Notes
- Default: the assistant never drafts prose (non-blocking owner question).
- The Authors Guild Human Authored programme counts AI help "to develop characters and plot" as outside its intent, even if no AI text appears. The ideation templates ("What does [character] want in this scene?", options, "What could go wrong here?") are character and plot development, so an author who uses them should not be told the work fits Human Authored (intent 065).
- Tier: core.
- Depends on: intent 044.
- Research (reports in `docs/research/`): ai AI-07, D8, §2.2.
