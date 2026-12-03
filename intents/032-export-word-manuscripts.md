---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Export Word manuscripts

## Goal
Write Word files with real named styles in two presets. "Manuscript" is standard submission format for agents and editors. "Standard" is ready for Vellum and Atticus.

## Scope
**In scope:**

- Our own OOXML writer with these styles:
  - Normal;
  - Heading 1 for chapter titles;
  - Scene Break;
  - Title, Author and Front Matter;
  - Block Quote.
- Footnotes and images.
- Optional Word comments from intent 028.
- The Manuscript preset:
  - 12 pt Times New Roman or Courier, double-spaced, 1" margins;
  - a surname / title / page header, right-aligned and not shown on page 1 (Word's "different first page");
  - each chapter on a new page, lowered;
  - `#` scene breaks;
  - a title page with name and contact details top left, the rounded word count top right, and the title centred about halfway down.
- Each chapter wrapped in a `carrel-ch-<id>` bookmark for intent 062.

**Out of scope:**

tracked-changes export; custom templates.

## Acceptance criteria
- [ ] The file opens without repair prompts in Word for Mac, Pages, LibreOffice and Google Docs.
- [ ] Every chapter shows as a Heading 1 in Word's navigation pane.
- [ ] Vellum or Atticus detects all chapters (manual check).
- [ ] The Manuscript preset meets the format checklist written in the intent.
- [ ] Re-importing through intent 031 gives the same structure.

## Notes
- Shunn format details were checked from Shunn's original text and secondary sources; shunn.net itself refused fetches. Write the checklist from them: 12 pt, double-spaced, at least 1" margins, 0.5" first-line indent, no blank lines between paragraphs, centred `#` on every scene break, no end marker.
- Word-count rounding on the title page: up to 1,500 words to the nearest 100; 1,500 to 10,000 to the nearest 500; 10,000 to 25,000 to the nearest 1,000; above 25,000 to the nearest 5,000, written with a thousands comma. Add one unit test.
- Modern Shunn accepts real italics. Classic Shunn (Courier, underline instead of italics) is at most an optional toggle, with low priority.
- Tier: core.
- Depends on: intent 011, intent 028.
- Research (reports in `docs/research/`): interop C4, D5; client C6.
