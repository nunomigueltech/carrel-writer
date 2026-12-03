---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Mark AI-written text in exports

## Goal
Give every export one defined, machine-readable way to say which text an AI wrote. The EU AI Act (Article 50(2)) requires this marking from launch, and several export intents mention it without owning the format. The author sees none of this unless AI text is actually present.

## Scope
**In scope:**

- One marking rule per export format, written into the export engine:
  - EPUB and HTML: a document-level metadata entry plus an attribute on each AI-origin span or block;
  - `.docx`: a custom document property plus a character style on AI-origin runs;
  - PDF: an XMP metadata entry;
  - Markdown and plain text: a front-matter field or header line, and a visible marker around AI-origin passages;
  - the `.carrel` archive: the `origin` marks kept exactly as stored.
- The source is the `ai` kind of the `origin` mark (intent 008). No other origin kind is marked.
- Exports with no AI-origin text carry no marking and no mention of AI.
- A plain one-line note in the export sheet, shown only when the export contains AI-origin text.
- Fixtures: one document with AI-origin text and one without, exported to every format.

**Out of scope:**

the authorship view and the human-authored record (intent 065); marking inside the app (intents 046 and 047); deciding whether a work qualifies for any certification.

## Acceptance criteria
- [ ] Each export format has a documented marking, and a test reads it back from the exported file.
- [ ] An export of a manuscript the author typed entirely contains no AI marking and no AI wording, in the file or in the export sheet.
- [ ] Removing the AI-origin text and exporting again removes the marking.
- [ ] The marking survives a round trip through the `.carrel` archive (intent 012).
- [ ] The legal review recorded in intent 042 has confirmed the form, or its open points are listed in Notes.

## Notes
- AI never writes into chapters (principle 3), so most manuscripts will carry no marking. The cases are notes documents, and AI-suggested fixes the author accepted.
- The export sheet stays silent unless there is something to say. Reason: no technical detail is shown unless it is necessary.
- This intent owns the marking format. Intents 011, 032, 033, 034 and 065 use it and do not define their own.
- Unverified: the exact technical form regulators expect. The Act says "machine-readable" without fixing a format. Check current guidance before building.
- Tier: core.
- Depends on: intent 008, intent 011.
- Research (reports in `docs/research/`): ai verification addendum, "Decisions at risk" item 6.
