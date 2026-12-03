---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Import Word documents

## Goal
Parse `.docx` into the intent 010 tree. This covers Google's "All tabs" download and the exports of most other writing tools.

## Scope
**In scope:**

- Reading with ZIPFoundation and `XMLParser`:
  - paragraphs and runs with marks;
  - Heading styles;
  - page breaks;
  - lists;
  - block quotes;
  - footnotes;
  - comments, with replies and resolved state;
  - images.
- Tracked changes are accepted all or rejected all at import.
- A "Coming from X" help page for Dabble, Novelcrafter, Atticus, LivingWriter, Ulysses and Scrivener exports.

**Out of scope:**

binary `.doc`; `.pages`; review-pass import (intent 062).

## Acceptance criteria
- [ ] Heading 1 chapters import with the correct count. A file without headings falls back to the heuristics.
- [ ] Italics, bold, footnotes and images survive.
- [ ] Comments arrive anchored, with author names.
- [ ] The intent 030 fixture exported from Google as an "All tabs" `.docx` imports with the right chapters, or the loss is shown in the import report.
- [ ] Import works on iOS.

## Notes
- Do not use `NSAttributedString.officeOpenXML`. Reason: it is macOS-only and drops comments.
- Tier: core.
- Depends on: intent 010, intent 028.
- Research (reports in `docs/research/`): interop C2, D3, D7.
