---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Deep-read the whole manuscript

## Goal
An occasional, opt-in critique of the whole manuscript (arcs, continuity across chapters, pacing over the book) using Sonnet 5.5, run as a lower-cost batch.

## Scope
**In scope:**

- An explicit start with a cost estimate.
- A `deepread` batch path in the gateway.
- A notification when done.
- Grouped anchored comments plus an overview.
- Cancellation.

**Out of scope:**

rewrites; running on a schedule.

## Acceptance criteria
- [ ] A 100K-word run completes for under $1 (measured).
- [ ] Results are anchored comments plus a summary, all AI-attributed.
- [ ] Cancelling stops further cost.

## Notes
- Bedrock batch needs S3 input/output jobs; Anthropic's batch API does not. Choose the simpler one at build time. Neither is verified.
- Tier: later.
- Depends on: intent 047, intent 041.
- Research (reports in `docs/research/`): ai AI-11, D12.
