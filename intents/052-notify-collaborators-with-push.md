---
status: pending
updated: 2026-12-03
owner: ""
area: collab
---

# Notify collaborators with push

## Goal
Tell the author and members about comments, invites and edits through APNs, in bundled digests, with an opt-out per category.

## Scope
**In scope:**

- A device token table.
- A trigger that writes to a `notifications` table, then a queue, then an Edge Function.
- A first-step spike that sends one push to a real device from the Edge Runtime, using a .p8 token-auth key over HTTP/2.
- Sending with a .p8 token-auth key over HTTP/2.
- A digest rule: at most one per hour per work.
- Pruning of invalid tokens.
- The push entitlement.

**Out of scope:**

marketing push.

## Acceptance criteria
- [ ] A comment produces a push within 1 minute, subject to the digest rule.
- [ ] Invalid tokens are pruned.
- [ ] Opt-out is honoured.
- [ ] No manuscript text appears in a payload.

## Notes
- HTTP/2 from Deno to APNs is unverified. Stock Deno's `fetch` negotiates HTTP/2, but no source shows token-auth APNs working from the Supabase Edge Runtime (a custom Deno build), and one forum thread reports a 200 response with no delivery. Fallback: the community client for Workers.
- Tier: later.
- Depends on: intent 050, intent 051.
- Research (reports in `docs/research/`): data L2, D10; product D32.
