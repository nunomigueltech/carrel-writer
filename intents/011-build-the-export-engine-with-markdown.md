---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Build the export engine with Markdown, text and HTML

## Goal
Build one compile step: options, then an export tree, then a format writer. It comes with an Export sheet of presets and the first three writers. Markdown output is also what the backup mirror (intent 013) writes.

## Scope
**In scope:**

- Options:
  - chapters to include;
  - front and back matter;
  - chapter heading style;
  - scene-break style;
  - whether to include notes;
  - metadata (title, author or pen name, language).
- Built-in presets, plus presets saved per project in the work document.
- An Export sheet on Mac and iOS, the share sheet and Save to Files.
- Writers:
  - Markdown, as a single file or a folder with YAML front matter;
  - plain text;
  - single-file HTML restricted to AO3's allowed tags.
- An "Export project as…" App Intent.

**Out of scope:**

DOCX, EPUB and PDF (intent 032–intent 034); the archive (intent 012).

## Acceptance criteria
- [ ] Excluding a chapter removes it from every format.
- [ ] Changing the scene-break style changes the output but not the manuscript.
- [ ] Front matter comes before chapter 1, and back matter after the last chapter.
- [ ] Saved presets survive a restart.
- [ ] Export works offline on both platforms.
- [ ] Markdown renders correctly in a CommonMark viewer, with GFM footnotes and `* * *` scene breaks. A folder export re-imports through intent 010 in the same order.
- [ ] Plain text contains no markup.
- [ ] A unit test checks the HTML against AO3's tag allowlist, with no inline `style`.

## Notes
- Writers are pure Swift in `CarrelModel` and tested on Linux. No pandoc. Reason: pandoc's GPL licence, and it does not run on iOS.
- Exports never include highlights. They do not carry `origin` marks, except that AI-origin text needs the machine-readable marking that intent 069 defines (EU AI Act Article 50(2) applies from launch).
- Tier: foundation.
- Depends on: intent 007.
- Research (reports in `docs/research/`): interop F2, C6, C9 (HTML part), D5, D6, D7, L7 (export App Intent); client C6, D3.
