---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Assemble grounded AI context

## Goal
Build the shared component that turns the author's project into a small, cacheable request. Every AI feature is then grounded in the author's world without a vector database.

## Scope
**In scope:**

- A project card.
- A world digest: one line per entry.
- Full entries retrieved for names that intent 022's matcher finds in the working window.
- Lazy chapter summaries of about 150 words, generated through `summarize`. They are stored on the device as AI-origin metadata, the author can view them, and they are refreshed after substantial changes.
- Stable ordering of the request prefix.
- A token budget under 100K, trimming the oldest summaries first. Tokens are counted with the target model's own tokenizer (newer Claude tokenizers give about 1.8 tokens per English word), because some models bill a higher rate above 100K prompt tokens.
- Respect for Human-only and "Keep this out of AI".

**Out of scope:**

embeddings; any server-side index.

## Acceptance criteria
- [ ] A request about a paragraph that names "Mara" includes Mara's entry and the digest, and nothing excluded.
- [ ] The prefix is byte-identical across two calls with no project changes.
- [ ] Requests never exceed the budget.
- [ ] The author can read the exact assembled context.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: core.
- Depends on: intent 042, intent 022.
- Research (reports in `docs/research/`): ai AI-06, D7.
