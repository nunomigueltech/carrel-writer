---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Build the editor bundle and bridge

## Goal
Build a ProseMirror bundle that loads a chapter document in the format intent 004 chose, edits it with basic formatting, and exchanges incremental changes with Swift over a typed bridge. It is developed and tested entirely on Linux.

## Scope
**In scope:**

- Bridge messages, all defined in one TypeScript file:
  - `load(bytes, settings)`
  - `changes(bytes, heads)`, debounced to 1 s or less
  - `applyRemote(changes)`
  - `selectionChanged`
  - `stats` (word count and typed-words delta)
  - `setTheme`
  - `focus`
  - `command(...)`
  - `setDecorations(kind, ranges)`
- Undo and redo that stay local to the user.
- ⌘↩ inserts a scene break.
- Light and dark typography CSS.
- The WebKit spellcheck attribute and Writing Tools off by default. Also set `writingsuggestions="false"` if inline predictions should stay off.
- Remote changes and decorations are queued while an IME composition is in progress and applied at `compositionend`.
- A notes mode using the notes schema.
- Playwright tests in WebKit.

**Out of scope:**

the native host (intent 006); origin rules (intent 008); highlighting (intent 023); comments (intent 028).

## Acceptance criteria
- [ ] A Playwright WebKit test loads the 10k-word fixture, types 500 characters, and the emitted changes decode to the expected ChapterDoc.
- [ ] Per-keystroke latency is under 16 ms in WebKit on CI.
- [ ] A remote change applied while typing keeps the caret and the selection, and does not break an in-progress IME composition.
- [ ] A fixture test checks the Swift mirror of the bridge enum.
- [ ] The bundle is self-contained and makes no network access. The JavaScript is 300 KB gzip or less, excluding the CRDT WASM; the WASM size is recorded.

## Notes
- Use raw ProseMirror, not Tiptap. Reason: the parts we would later need from Tiptap are paid and cloud-tied.
- Verify that ProseMirror history and the binding's remote changes do not undo each other.
- Tier: foundation.
- Depends on: intent 003, intent 004.
- Research (reports in `docs/research/`): client F4, D3; data D3 (binding); product D5 (scene break), D13 and D16 (decoration hooks); ai D17.
