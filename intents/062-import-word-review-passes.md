---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Import Word review passes

## Goal
Close the round trip for editors who only use Word. A `.docx` that Carrel exported and an editor marked up comes back as a named review pass of suggestions and comments, attributed to the editor.

## Scope
**In scope:**

- Map `w:ins`, `w:del` and comments with replies through the `carrel-ch-*` bookmarks.
- Detect untracked edits by diffing against the exported snapshot.
- A fallback to paragraph diff with a warning.

**Out of scope:**

merging arbitrary `.docx` files that Carrel did not export.

## Acceptance criteria
- [ ] A fixture with an insert, a delete, a comment with a reply and one untracked edit produces the matching suggestions and comments.
- [ ] Accept-all matches Word's accept-all.
- [ ] A file whose bookmarks were stripped falls back to paragraph diff with a warning.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 031, intent 032, intent 053.
- Research (reports in `docs/research/`): interop L4, D8, D9.4.
