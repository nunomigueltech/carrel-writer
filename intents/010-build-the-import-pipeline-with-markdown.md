---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Build the import pipeline with Markdown and text

## Goal
Every importer parses into one `ImportedProject` tree. A shared preview screen lets the author check and change the mapping, and one committer writes the result into a new work. The first importers are Markdown (file, folder, Obsidian vault, TextBundle), plain text and RTF.

## Scope
**In scope:**

- Tree types: parts, chapters, notes, comments, entities, assets, metadata, source ids.
- Chapter detection, in order: Heading 1 or Title style; a page break followed by a short line; "Chapter N", "Prologue" or "Epilogue" lines; scene breaks from `***`, `#` or a centred glyph line.
- A preview showing counts, where each node's role (chapter, scene break, note, skip) can be changed.
- Commit with the `imported` origin.
- An import report listing anything dropped.
- Markdown details: YAML front matter becomes tags; `[[wikilinks]]` into a chosen world folder become entries and links.

**Out of scope:**

Google Docs (intent 030); DOCX (intent 031); Scrivener (intent 059); EPUB and AO3 (intent 060); merging into an existing work (intent 061).

## Acceptance criteria
- [ ] A fixture tree with parts, chapters, notes and images commits with identical structure and counts.
- [ ] A flat text with "Chapter One…Three", `***` breaks and a Prologue splits into 4 chapters with the right scene breaks.
- [ ] A role change in the preview is reflected after commit.
- [ ] A vault with `Manuscript/01 Chapter.md…` and `Characters/*.md` imports chapters in order, with characters as entries and wikilinks resolved.
- [ ] RTF italics survive.
- [ ] Unsupported elements appear in the import report.

## Notes
- Comments in the tree are kept in the import report until intent 028 adds the comment committer.
- Sources with scenes map to titled scene breaks, because there are no Scene objects.
- Tier: foundation.
- Depends on: intent 007, intent 008.
- Research (reports in `docs/research/`): interop F1, C3, D3, D4; product D5.
