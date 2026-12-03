---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Run the AI gateway and its app client

## Goal
Build the one place where all model calls go: a Supabase Edge Function, `ai-proxy`, plus a Swift client. Keys never ship in the app, and quotas are enforced on the server. Changing a model needs no app release because routing lives in a server-side table.

## Scope
**In scope:**

- **Server**
  - Checks on every request: JWT, `profiles.ai_enabled`, and the project's AI permission.
  - `POST /ai/{feature}` for `ideate`, `cowork`, `critique`, `summarize`, `route-capture`, streaming over SSE.
  - An `ai_routes` table (feature → provider, model, effort, max tokens, enabled) with a kill switch per feature. The gateway is provider-neutral. The model for each feature is chosen by the bake-off in intent 043, not here. Any model used to wire up the gateway before then is a throwaway config row, not a decision.
  - `max_tokens` capped per route so a stream ends well under the Edge Function wall clock (400 s on paid plans, and the response must start within 150 s).
  - Versioned system prompts and output schemas stored in `backend/`.
  - Prompt-cache ordering: system, then project card, then digest.
  - An `ai_usage` table holding metadata only. The monthly cost budget and per-feature rate limits are enforced here. Responses carry `quota_state`.
  - A pre-flight cost estimate.
  - Provider refusals normalised to `{refused, reason_category}`.
  - A per-user cost admin view.
  - Provider adapters for the shortlisted providers (Amazon Bedrock, Google, OpenAI, Anthropic and optionally Mistral), added as the bake-off needs them.
- **Client**
  - A Swift streaming client.
  - Error, refusal and quota handling.

**Out of scope:**

the gate and its UI (intent 042); per-feature prompts (intent 045–intent 047); the batch path (intent 064).

## Acceptance criteria
- [ ] The first step: one provider response streams through `ai-proxy` in the Edge Runtime, using a throwaway route. For a Bedrock-hosted model there is no known example of streaming in the Edge Runtime, so the fallbacks are the Anthropic Bedrock SDK (works under Deno through `npm:`) or a hand-signed SigV4 `fetch`.
- [ ] The app binary contains no provider key.
- [ ] A user with AI off gets 403. A user over quota gets 429 with a reset time.
- [ ] Switching a feature's model in `ai_routes` takes effect with no app update.
- [ ] A forced refusal shows "The assistant skipped this passage".
- [ ] Logs contain no prompt or response text.
- [ ] Provider retention is documented as none for every route that is switched on, with residency (EU or not) recorded per route.
- [ ] Repeated calls show cached tokens greater than 0.

## Notes
- This is the only AI proxy. data C6 and ai AI-03 are merged here.
- Defaults:
  - EU region where the chosen provider offers one. Record any route that is not EU.
  - A cap of about $1.50 per author per month for interactive features. Whole-manuscript deep reads (intent 064) are metered separately.
  - Free during the beta.
  - No bring-your-own-key.
- Estimated cost, with the cheapest candidates: about $0.54 typical and $2.70 heavy per author per month (the first research pass said $0.36 and $2.15). The final figure comes after the bake-off. Interactive features alone reach about $1.53 under heavy use, and deep reads bring the total to about $2.7.
- Token counts: newer Claude tokenizers give about 1.8 tokens per English word, so a 100K-word manuscript is about 180K tokens, not 120K. Count tokens with the target model's tokenizer. Some models bill a higher rate above 100K prompt tokens.
- If a Bedrock-hosted Claude model wins:
  - Call the EU geo profile (`eu.` prefix) from eu-central-1. EU geo endpoints carry a 10% premium over global ones.
  - Set `data_retention_mode: none` by API in each EU Region of the profile (there is no console UI at launch), and add an SCP that denies other modes. Bedrock then writes nothing to durable storage and shares nothing with the model provider.
  - Check model access in the console: the newest Claude models are not open to all Bedrock customers.
  - Bedrock supports explicit cache breakpoints only, which the proxy places. The minimum cacheable prefix is 512 tokens.
  - The AWS SDK under Deno needs a file-system mock (Supabase's own example does this).
  - Anthropic's own API has no EU inference and may keep flagged content for up to 2 years, so it is not an EU fallback.
- Residency and retention differ by provider: gpt-6-luna on Bedrock is US or global only, and OpenAI keeps flagged traffic for 30 days unless the account is approved for zero retention; Gemini paid-tier data is not used for training, but no zero-retention statement was found; Amazon Ergo has no EU profile.
- The Edge Function wall clock cannot be raised on hosted Supabase, and `EdgeRuntime.waitUntil` does not extend it. Intent 064 has to take this into account.
- Tier: core.
- Depends on: intent 014.
- Research (reports in `docs/research/`): data C6, D12; ai D1, D2, D3, D5, §2.4, AI-03; ai open Q2.
