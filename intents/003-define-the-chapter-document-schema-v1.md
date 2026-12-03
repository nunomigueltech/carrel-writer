---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Define the chapter document schema v1

## Goal
Fix the documented, versioned **ChapterDoc** format before any editor or store code exists. ChapterDoc is ProseMirror-compatible JSON, and it is what every Swift and TypeScript component reads, whatever the CRDT encoding underneath. It must hold everything the first user's imports contain, so that nothing is lost.

## Scope
**In scope:**

- The TypeScript ProseMirror schema.
  - Nodes: `doc`, `paragraph` (with an `align` attribute), `heading` levels 1–3, `blockquote`, bullet and ordered lists, `scene_break` (with an optional title), `image` (asset id and alt text), inline `footnote`, `verse`, `hard_break`, `text`.
  - Marks: `em`, `strong`, `underline`, `strike`, `sup`, `sub`, `link`, and `origin` (kind plus optional request id).
- A notes variant for notes documents, adding an `entity_link` inline node and a reserved `assistant_note` block.
- Reserved names for the v2 suggestion marks.
- A JSON Schema.
- 10 or more golden fixtures, including a 10k-word chapter, a Japanese sample and an Arabic sample.
- Fixtures for the block shapes that CRDT bindings handle badly: a `scene_break` between two paragraphs, two blockquotes in a row, and adjacent paragraphs of the same type.
- Swift Codable types.
- Plain text and word count implemented identically in TypeScript and Swift.
- `schemaVersion` with a migration hook.

**Out of scope:**

- Comment anchoring (intent 028). Comments are not marks.
- The CRDT mapping (intent 004).
- Export writers (intent 011).

## Acceptance criteria
- [ ] Every fixture round-trips byte-stable through Swift decode/encode and through TypeScript `Node.fromJSON`/`toJSON`.
- [ ] Word counts match between Swift and TypeScript on every fixture. The rules for curly quotes, em-dashes, hyphenation and CJK characters are documented.
- [ ] `schemaVersion` is present, and the v1 migration hook is a no-op.
- [ ] CI fails if the fixtures and the schema diverge.
- [ ] A schema document describes every node and mark.

## Notes
- World-name highlights are never stored; they are decorations. Reason: keeps the manuscript clean and the highlights current.
- An `origin` mark only appears on text the author did not type. No mark means typed by the author. Reason: keeps documents small.
- There are no Scene objects (product D5). Imported scene structure maps to a titled `scene_break`.
- `scene_break` is a leaf block, like `<hr>`. `@automerge/prosemirror` crashes on load with a leaf block (its issue 25, fix PR open), so the CRDT mapping in intent 004 must treat it as an embed block.
- Tier: foundation.
- Depends on: intent 001.
- Research (reports in `docs/research/`): client F3, D3; interop §2 items 4, 5, 10, 11; ai D10, AI-02 (origin mark); data D3 item 5; product D5, D8, D34 (CJK and RTL word counting).
