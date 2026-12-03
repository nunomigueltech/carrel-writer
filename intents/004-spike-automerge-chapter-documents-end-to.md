---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Spike Automerge chapter documents end to end

## Goal
Prove or reject the central format decision. Automerge is canonical. The `@automerge/prosemirror` binding edits it in JavaScript, and automerge-swift reads and merges the same bytes in Swift. This spike runs without a device. How the editor feels on a device is intent 006.

## Scope
**In scope:**

- A throwaway harness in Node or headless WebKit, plus a macOS Swift test.
- Writing every intent 003 fixture through the binding.
- A Swift `ChapterReader` prototype that turns the bytes into ChapterDoc.
- Merging two offline copies.
- Checking out earlier heads.
- Behaviour when typing inside an `origin`-marked span.
- Automerge cursors used as comment anchors.
- Binding several rich-text fields inside one document by path (notes and entries).
- Sizes and timings for a 10k-word chapter, and for a 150k-word book stored as 30 chapter documents plus a work document, all with history.
- Whether automerge-swift builds on Linux.
- Loro as the second candidate if Automerge fails.

**Out of scope:**

networking (exchange bytes by file); UI; iPhone measurements (intent 006).

## Acceptance criteria
- [ ] Swift's ChapterDoc for every fixture written in JavaScript equals the golden JSON.
- [ ] Concurrent offline edits on two copies merge with no lost text, and marks survive.
- [ ] Checking out earlier heads renders the old text.
- [ ] Cursor anchors survive inserts and deletes around them, and survive a merge.
- [ ] The written results record:
  - load time and per-keystroke apply time for the 10k-word chapter (target under 16 ms);
  - total bytes for the 150k-word book with full history;
  - whether path binding works.
- [ ] A written verdict, with numbers: Automerge, Loro, or fallback.

## Notes
- Fallback chain:
  1. Loro (`loro-prosemirror` plus `loro-swift`).
  2. ProseMirror JSON canonical in GRDB, with revision snapshots and paragraph-level three-way merge. A conflict copy is made only on a true same-paragraph clash (data D3 fallback, client D5).
- The ChapterDoc schema is unchanged in every case.
- Do not use automerge-repo, which is dormant.
- The Swift half needs a Mac or a macOS CI runner if automerge-swift does not build on Linux.
- Tier: foundation.
- Depends on: intent 003.
- Research (reports in `docs/research/`): data F1, D3, D4, §6 Q1; client D3 (CRDT notes), D5 item 9; ai D10.
