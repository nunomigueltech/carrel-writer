---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Export print-ready PDF

## Goal
Produce a book-interior PDF for self-publishers who do not use Vellum or Atticus.

## Scope
**In scope:**

- Trim presets: 5×8, 5.5×8.5 and 6×9 in.
- Mirrored margins, with the gutter set from page count per KDP's table.
- Embedded fonts and no bleed.
- A chapter-opening style and running heads.

**Out of scope:**

covers; bleed images.

## Acceptance criteria
- [ ] A 300-page fixture passes KDP's print previewer with no margin or font errors (manual).
- [ ] Gutter changes at the page-count thresholds (unit test).

## Notes
- Default: "later", because the assumed hand-off is `.docx` to Vellum or Atticus. Move it up if the first user prints without those tools (non-blocking question).
- Tier: later.
- Depends on: intent 034.
- Research (reports in `docs/research/`): interop L5, D5; interop open Q2.
