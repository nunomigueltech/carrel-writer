---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Pick AI models with a bake-off on real material

## Goal
Before locking the routing table, compare candidate models on the first user's real material. The owner and the first user score the results blind. How well small models handle fiction is unverified.

## Scope
**In scope:**

- About 30 cases: 10 ideation, 10 coworking, 5 chapter critiques and 5 capture-routing. They come from a consenting real project or a sample.
- Candidates:
  - Haiku 5.5 with thinking off;
  - gpt-6-luna;
  - Nova 2 Lite;
  - Gemini 3.1 Flash-Lite;
  - Sonnet 5.5 for critique;
  - optionally Apple's Private Cloud Compute model.
- Blind side-by-side ratings.
- Latency, cost and refusal rate on dark material.
- Closing the verification gaps listed in the ai report.

**Out of scope:**

building features; LLM judges beyond a sanity pass.

## Acceptance criteria
- [ ] A results table per model per feature: rating, median time to first token, cost per call and refusals.
- [ ] The routing table is updated or confirmed, with a written rationale.
- [ ] Prices are confirmed on the day of the run.
- [ ] Whether Haiku 5.5 is on Bedrock in the target region is confirmed or ruled out.

## Notes
- The routes can be called through the gateway, or through a direct script with the same prompts.
- The results feed the mature-route decision (the held mature-content AI route proposal).
- Tier: core.
- Depends on: intent 041.
- Research (reports in `docs/research/`): ai AI-05, D1, D6, Sources § Gaps.
