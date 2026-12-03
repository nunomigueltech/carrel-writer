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
  - An `ai_routes` table (feature → provider, model, effort, max tokens, enabled) with a kill switch per feature.
  - Versioned system prompts and output schemas stored in `backend/`.
  - Prompt-cache ordering: system, then project card, then digest.
  - An `ai_usage` table holding metadata only. The monthly cost budget and per-feature rate limits are enforced here. Responses carry `quota_state`.
  - A pre-flight cost estimate.
  - Provider refusals normalised to `{refused, reason_category}`.
  - A per-user cost admin view.
  - Initial route: Claude Haiku 5.5 on Bedrock via an IAM key limited to `bedrock:InvokeModel*`, with no retention.
- **Client**
  - A Swift streaming client.
  - Error, refusal and quota handling.

**Out of scope:**

the gate and its UI (intent 042); per-feature prompts (intent 045–intent 047); the batch path (intent 064).

## Acceptance criteria
- [ ] The app binary contains no provider key.
- [ ] A user with AI off gets 403. A user over quota gets 429 with a reset time.
- [ ] Switching a feature's model in `ai_routes` takes effect with no app update.
- [ ] A forced refusal shows "The assistant skipped this passage".
- [ ] Logs contain no prompt or response text.
- [ ] Provider retention is documented as none.
- [ ] Repeated calls show cached tokens greater than 0.

## Notes
- This is the only AI proxy. data C6 and ai AI-03 are merged here.
- Defaults:
  - EU region. If Haiku 5.5 is not on Bedrock there, use Anthropic's API with its no-retention default.
  - A cap of about $1.50 per author per month.
  - Free during the beta.
  - No bring-your-own-key.
- Unverified: Edge Function time limits for long streams; the AWS SDK under Deno.
- Tier: core.
- Depends on: intent 014.
- Research (reports in `docs/research/`): data C6, D12; ai D1, D2, D3, D5, §2.4, AI-03; ai open Q2.
