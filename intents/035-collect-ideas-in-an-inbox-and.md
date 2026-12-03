---
status: pending
updated: 2026-12-03
owner: ""
area: capture
---

# Collect ideas in an inbox and file them

## Goal
Give every captured idea one home, the Ideas inbox (this is how "a dropbox" is read). Each idea can be filed to its place in one gesture. Non-AI suggestions based on name matching help with filing.

## Scope
**In scope:**

- A per-user inbox document holding text, image and voice items, each with an optional work.
- An inbox list on Mac and iPhone.
- Filing on Mac by dragging to the sidebar or with ⌘→, and on iPhone by swiping right.
- Filing targets:
  - chapter notes or to-dos;
  - an entry body;
  - a new entry;
  - an open thread;
  - the cursor position.
- A "from Inbox, <date>" stamp.
- Suggestions such as "mentions Mara, Ch 7?".
- No badge by default.

**Out of scope:**

capture surfaces (intent 036); voice (intent 037); AI filing (intent 066).

## Acceptance criteria
- [ ] On each platform, an idea can be filed to a Ch 4 to-do in 2 interactions or fewer.
- [ ] Filed ideas leave the inbox and keep their capture date.
- [ ] The inbox shows no badge by default.
- [ ] A capture that names an entry suggests that entry and the chapters that mention it.
- [ ] The inbox syncs once intent 015 is in place.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: core.
- Depends on: intent 007, intent 018, intent 021, intent 022.
- Research (reports in `docs/research/`): product P15, D19; client C8; data C7 (inbox document), D11; ai AI-13 (non-AI filing suggestions).
