---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Deep-read the whole manuscript

## Goal
An occasional, opt-in critique of the whole manuscript (arcs, continuity across chapters, pacing over the book). The gateway runs it as an on-demand job with zero retention, using the model that the deep-read part of the intent 043 bake-off picks.

## Scope
**In scope:**

- An explicit start with a cost estimate.
- A `deepread` route in the gateway, run on demand (not as a provider batch). It meters separately from the interactive cap, for example one included run a month, with the pre-flight estimate above. It must fit the Edge Function wall clock (400 s on paid plans) or be split into short calls.
- A notification when done.
- Grouped anchored comments plus an overview.
- Cancellation.

**Out of scope:**

rewrites; running on a schedule.

## Acceptance criteria
- [ ] A 100K-word run (about 180K tokens) completes for under $1 (measured). The estimate is about $0.20 to $0.46 a run, depending on the candidate.
- [ ] Results are anchored comments plus a summary, all AI-attributed.
- [ ] Cancelling stops further cost.

## Notes
- There is no half-price batch with zero retention on any route the architecture allows. Bedrock lists batch as unsupported for the Claude models checked, and Anthropic's Message Batches API keeps data for 29 days and is not eligible for zero retention. So the deep read is not a batch, and it is not half price.
- Deep-read candidates for the bake-off: Claude Sonnet 5.5 (low and medium; it cannot turn thinking off), Gemini 3.8 Flash (its price doubles on 2027-01-01), Amazon Ergo-1.0 at low effort (it always reasons, which does not matter for an async job; it has no EU profile), gpt-6.1-terra, and the inline winner at higher effort.
- Tier: later.
- Depends on: intent 047, intent 041.
- Research (reports in `docs/research/`): ai AI-11, D12.
