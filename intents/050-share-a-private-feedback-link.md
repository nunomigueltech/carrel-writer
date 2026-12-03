---
status: pending
updated: 2026-12-03
owner: ""
area: collab
---

# Share a private feedback link

## Goal
This is the first collaboration step. The author shares a work, or chosen chapters, as a private link. Beta readers read and comment in a browser with only a name, and their comments come back into the author's margin.

## Scope
**In scope:**

- A `share_links` table holding a token hash, the work, the chapters, an expiry and a revoked flag.
- A `share` Edge Function that serves snapshots for valid tokens. It returns JSON for the static reader, never HTML.
- The same function accepts comment changes that touch only the comments document.
- Rate limiting.
- Commenting on ranges in the web reader.
- A share sheet with link, expiry and revoke.
- Reader comments shown per chapter in intent 028, with resolve and reply.

**Out of scope:**

suggestions (intent 053); app-user sharing (intent 051); push (intent 052).

## Acceptance criteria
- [ ] A reader with only the link can comment on a sentence.
- [ ] The comment appears anchored in the author's app within 1 minute.
- [ ] Revoking the link blocks access immediately.
- [ ] Comments survive edits around their anchors.
- [ ] Tests show the function rejects any write outside the comments document.

## Notes
- No reader account. Reason: beta readers will not install an app or sign up.
- Tier: later.
- Depends on: intent 049, intent 028, intent 014.
- Research (reports in `docs/research/`): product P32, D31; client L4, D2; data D8.
