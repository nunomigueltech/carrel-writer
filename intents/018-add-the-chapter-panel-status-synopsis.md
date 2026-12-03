---
status: pending
updated: 2026-12-03
owner: ""
area: planning
---

# Add the chapter panel: status, synopsis, notes, to-dos

## Goal
Give each chapter a synopsis line, to-dos and free notes in a side panel (a sheet on iPhone). This replaces the first user's per-chapter notes in Google Docs. The sidebar also gains Part headers and status dots.

## Scope
**In scope:**

- The panel, toggled with ⌘⌥0 on Mac, and a sheet on iPhone that opens without dismissing the keyboard.
- Synopsis, shown as a sidebar tooltip on Mac.
- To-dos: add, check, reorder, ⌘⇧T quick add and an accessory-bar button.
- Rich-text notes using the editor bundle in notes mode.
- Part headers in the sidebar.
- Status (Idea, Drafting, Revising, Done) shown as a dot with a VoiceOver label.
- Setting a chapter to Done prompts about open to-dos.
- Per-chapter word counts in the sidebar.

**Out of scope:**

carry-forward (intent 019); links in notes (intent 025); custom statuses.

## Acceptance criteria
- [ ] A to-do can be added from the keyboard without leaving the editor.
- [ ] The panel follows the selected chapter.
- [ ] Reordering and status changes persist, and sync once intent 015 is in place.
- [ ] Done prompts about open to-dos.
- [ ] Notes support the editor's styles.

## Notes
- Notes use ProseMirror, not SwiftUI `TextEditor` (overriding client C2). Reason: coworking (intent 046) needs AI note blocks, origin marks and CRDT text in notes.
- Tier: core.
- Depends on: intent 009.
- Research (reports in `docs/research/`): product P05, P06, D5, D11, D12 (panel), D30; client C2.
