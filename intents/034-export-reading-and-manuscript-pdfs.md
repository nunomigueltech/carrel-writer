---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Export reading and manuscript PDFs

## Goal
Produce paginated PDFs for beta readers and home printing, in two presets: Manuscript and Reading (book typography). They render from the export HTML and CSS.

## Scope
**In scope:**

- A short rendering spike: WebKit PDF output versus the platform print renderers.
- Page numbers.
- Each chapter on a new page.
- A PDF outline of chapters.

**Out of scope:**

trim sizes and gutters (intent 063).

## Acceptance criteria
- [ ] Output is multi-page with page numbers, chapters on new pages, and working outline bookmarks.
- [ ] Export works offline on both platforms.
- [ ] A 120k-word fixture renders in about 30 s or less on a recent iPhone (target to adjust after the spike).

## Notes
- The rendering path is unverified; it is the first task of this intent.
- Tier: core.
- Depends on: intent 011.
- Research (reports in `docs/research/`): interop C7, D5, D7; client C6.
