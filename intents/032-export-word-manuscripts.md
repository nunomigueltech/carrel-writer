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
  - a surname / title / page header;
  - each chapter on a new page, lowered;
  - `#` scene breaks;
  - a title page with the word count.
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
- Shunn format details are unverified. Check them before writing the checklist.
- Tier: core.
- Depends on: intent 011, intent 028.
- Research (reports in `docs/research/`): interop C4, D5; client C6.
