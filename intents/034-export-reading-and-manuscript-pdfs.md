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

- A short rendering spike comparing the print paths only: `viewPrintFormatter` inside a `UIPrintPageRenderer` on iOS, and `WKWebView.printOperation` on macOS (TextKit as the fallback). `WKWebView.createPDF` is ruled out, because it makes one tall page. A spike question is whether CSS page breaks are honoured on the print path.
- Page numbers.
- Each chapter on a new page.
- A PDF outline of chapters, added by post-processing with PDFKit (`PDFOutline`, with page indices recorded during layout), because neither print path writes an outline.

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
