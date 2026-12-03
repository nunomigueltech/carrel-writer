---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Build a read-only reader for the app and the web

## Goal
Build one read-only reading view from the editor bundle. In the app it is "Read mode": the whole manuscript as a paginated, book-styled read. As a static web build it is the reader that feedback links (intent 050) open.

## Scope
**In scope:**

- A read-only mode of the bundle.
- Continuous and paginated reading.
- Themes.
- Position memory.
- In-app Read mode on Mac and iPhone.
- A static web build that loads document snapshots through a scoped token API.
- Hosting the web build.

**Out of scope:**

commenting (intent 050); a web editor (not planned).

## Acceptance criteria
- [ ] The whole manuscript reads in chapter order with titles on both platforms.
- [ ] Reading position is restored.
- [ ] The web build renders a fixture work in Safari, Chrome and Firefox from a token-scoped snapshot.
- [ ] The web build contains no editing code paths.

## Notes
- Host: a static host on a free tier (for example Cloudflare Pages). This is a decision, not just a default: Supabase Storage and Edge Functions serve HTML as `text/plain` unless the paid Custom Domain add-on is on.
- The web reader may use the JS automerge-repo if intent 004 picks Automerge, since only automerge-repo-swift is dormant.
- Tier: later.
- Depends on: intent 005, intent 015.
- Research (reports in `docs/research/`): product P39, D38; client L4, D2.
