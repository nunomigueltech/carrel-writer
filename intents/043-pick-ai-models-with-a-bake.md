---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Pick AI models with a bake-off on real material

## Goal
Choose the model for each AI feature. No model is pre-chosen. The first research pass picked Claude Haiku on price and hosting, with no evidence of fiction quality, and the owner rejected that pick. The gateway (intent 041) is provider-neutral, so this bake-off decides. The owner and the first user score the results blind, on their real material.

## Scope
**In scope:**

- About 30 cases: 10 ideation, 10 coworking, 5 chapter critiques and 5 capture-routing. They come from a consenting real project or a sample. Add a deep-read case on a whole manuscript.
- Candidates (the shortlist, checked 2026-12-03). Each is tested at its fastest setting for inline features and at a moderate setting for critique.
  - Inline features (ideation, coworking, capture routing):
    - Claude Haiku 5.5, thinking off and low;
    - gpt-6-luna, effort `none` and low;
    - Gemini 3.5 Flash-Lite (it replaces 3.1 Flash-Lite);
    - Nova 2 Lite, non-reasoning;
    - optionally Mistral Small 4, as an EU-vendor control.
  - Chapter critique and deep read:
    - Claude Sonnet 5.5, low and medium (it cannot turn thinking off);
    - Gemini 3.8 Flash (its price doubles on 2027-01-01);
    - Amazon Ergo-1.0, low effort;
    - gpt-6.1-terra;
    - the inline winner at higher effort.
  - Amazon Ergo is excluded from inline features, because it always reasons (17.1 s to the first answer, verified), but it is a deep-read candidate.
  - Optionally Apple's Private Cloud Compute model, which reaches only OS 27 devices and is free only under the App Store Small Business Program with fewer than 2M first-time downloads.
- Blind side-by-side ratings.
- Scoring on six things: fiction-assistance quality, latency, cost, fiction content policy, EU residency and zero retention.
- Latency, cost and refusal rate on the first user's darkest material, recorded for every candidate with its EU-residency status (EU geo profile, global only, or another vendor) and its zero-retention status.
- Latency with reasoning off, which is unmeasured for most candidates and decides the intent 045 target (first card under 2.5 s).
- Closing the verification gaps listed in the ai report.

**Out of scope:**

building features; LLM judges beyond a sanity pass.

## Acceptance criteria
- [ ] A results table per model per feature: rating, median time to first token, cost per call, refusals, EU residency and zero-retention status.
- [ ] The routing table is updated or confirmed, with a written rationale.
- [ ] Prices are confirmed on the day of the run.
- [ ] For every candidate, the EU-residency and retention status is confirmed on the day of the run.
- [ ] If a Bedrock-hosted Claude model is a finalist, model access in the target region is confirmed or ruled out.

## Notes
- The routes can be called through the gateway, or through a direct script with the same prompts.
- The results feed the mature-route decision (the held mature-content AI route proposal). Lowering Gemini's safety filter does not lift Google's ban on pornographic content, and Nova's moderation customisation is limited to Nova v1, needs approval and is US-only, so neither is a clean mature route. Anthropic's usage policy bans sexual content with no fiction exemption. How each model critiques the author's own explicit scene is unverified, so the refusal test must measure it.
- Evidence so far, all of it about prose generation, which Carrel never does: on LMArena Creative Writing and EQ-Bench, Gemini Flash-Lite and gpt-6-luna rank above Haiku 5.5 in the low-price tier, and Haiku ranks above Nova 2 Lite. At mid price Gemini 3.8 Flash and Sonnet 5.5 lead. EQ-Bench is judged by a Claude model, a possible same-family bias. No benchmark measures good questions or editorial critique, so none of this is decisive.
- Hosting facts: on Bedrock, the Claude models and the Nova models have an EU geo profile and zero retention with no extra approval. gpt-6-luna on Bedrock is US or global only, and OpenAI keeps flagged traffic for 30 days unless the account is approved for zero retention. Gemini paid-tier data is not used for training, but no zero-retention statement was found, and Gemini is not on Bedrock. Amazon Ergo has no EU profile. Mistral's retention terms and fiction policy were not checked.
- Nova 2 Lite's end-of-life date (no sooner than 2026-12-02) has passed, so it may be retired with notice. Flag that risk if it wins.
- Tier: core.
- Depends on: intent 041.
- Research (reports in `docs/research/`): ai AI-05, D1, D6, Sources § Gaps.
