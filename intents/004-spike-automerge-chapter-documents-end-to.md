---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Spike Automerge chapter documents end to end

## Goal
Choose the CRDT for chapter documents and prove the choice. Automerge is the lead candidate and Loro the second. This spike runs both through the same fixtures and picks one. The binding edits the document in JavaScript, and the Swift library reads and merges the same bytes in Swift. The spike runs without a device. How the editor feels on a device is intent 006.

## Scope
**In scope:**

- A throwaway harness in Node or headless WebKit, plus a macOS Swift test (the macOS GitHub runner from intent 001 is enough).
- Writing every intent 003 fixture through the binding, for Automerge first and then Loro. The fixtures must include a scene break between two paragraphs, adjacent blocks of the same type and two blockquotes in a row.
- A Swift `ChapterReader` prototype that turns the bytes into ChapterDoc. Record whether it works on released automerge-swift 0.7.2, which exposes marks and cursors but no block or span API, by reading the raw block-marker objects; or whether it needs automerge-swift PR 249 ("Expose rich text blocks and spans to Swift") or a fork. Do the same check for loro-swift.
- Merging two offline copies, including cross-block deletes.
- Checking out earlier heads.
- Behaviour when typing inside an `origin`-marked span. Define `origin` with `inclusive: false`, which the binding maps to expand `none`, so newly typed characters are unmarked (intent 008). The binding cannot express expand `before` or `after`.
- Cursors used as comment anchors.
- Binding several rich-text fields inside one document by path (notes and entries).
- Sizes and timings for a 10k-word chapter, and for a 150k-word book stored as 30 chapter documents plus a work document, all with history. Record the saved size and the chunk growth, uncompacted and compacted.
- Memory after load and after 1,000 edits, in a WebKit run.

**Out of scope:**

networking (exchange bytes by file); UI; iPhone measurements (intent 006).

## Acceptance criteria
- [ ] Swift's ChapterDoc for every fixture written in JavaScript equals the golden JSON.
- [ ] Concurrent offline edits on two copies merge with no lost text, and marks survive.
- [ ] A merge that breaks the ProseMirror schema is repaired, not fatal. Tests cover adjacent same-type blocks, a delete across blocks and two blockquotes in a row.
- [ ] Checking out earlier heads renders the old text.
- [ ] Cursor anchors survive inserts and deletes around them, and survive a merge.
- [ ] The written results record:
  - load time and per-keystroke apply time for the 10k-word chapter (target under 16 ms);
  - total bytes for the 150k-word book with full history, and chunk growth before compaction;
  - memory after load and after 1,000 edits (Automerge issue 1738 reports a buffer kept per edit);
  - whether path binding works;
  - whether the Swift `ChapterReader` needs a fork or an unreleased branch.
- [ ] A written verdict, with numbers: Automerge, Loro, or fallback.

## Notes
- Known facts, checked 2026-12-03:
  - automerge-swift 0.7.2 (2025-12-20) does not build on Linux. The block is deliberate, and upstream issue 201 has been open since 2024-11. Marks, cursors, `spliceText` and `updateText` are public. `splitBlock`, `joinBlock` and `spans()` are not, and PR 249 is open. It has no watchOS target.
  - `@automerge/prosemirror` 0.2.0 is beta and has been quiet since February 2026. A leaf block like `<hr>` crashes load (issue 25, fix PR 49 open). Merged content can violate the schema (issue 41), adjacent same-type nodes merge in transit (issue 42) and deletion across blocks is incompletely mirrored (issue 44). The path is an array into the document, and the handle is a small interface, so automerge-repo is not needed.
  - Loro: `loro-prosemirror` 0.4.4 (2026-08-22) supports cursors, undo and several editors on one document. `loro-swift` 1.19.1 (2026-11-24) is released often but still says "experimental", is Apple-only, and exposes `mark`, `getRichtextValue`, `applyDelta` and `getCursor`. It has the same no-Linux limit.
  - Automerge 3 cut memory a lot, but the best case was a pasted text. Typed prose may differ.
  - There are no measurements of Automerge WASM in WKWebView. Issue reports about iOS memory and WebKit bug reports about the wasm compile thread are the risk evidence (intent 006 measures on the device).
- Fallback chain:
  1. The other candidate (Loro if Automerge fails, Automerge if Loro fails).
  2. ProseMirror JSON canonical in GRDB, with revision snapshots and paragraph-level three-way merge. A conflict copy is made only on a true same-paragraph clash (data D3 fallback, client D5).
- The ChapterDoc schema is unchanged in every case.
- Do not use automerge-repo-swift, which is dormant. The JS automerge-repo is active but not needed, because the binding takes a minimal handle.
- The Swift half needs a Mac or the free GitHub-hosted macOS runner, because neither Swift library builds on Linux. One research note says automerge-swift can be built on Linux by compiling its Rust FFI by hand. The source code says it refuses to compile. This spike should settle which is true, and intent 001 should shrink its macOS job if it works.
- Tier: foundation.
- Depends on: intent 003.
- Research (reports in `docs/research/`): data F1, D3, D4, §6 Q1; client D3 (CRDT notes), D5 item 9; ai D10.
