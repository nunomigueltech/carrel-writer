---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Search everything

## Goal
One search box finds anything the author has written or collected: chapters, chapter notes, book notes, world entries, ideas, comments and research. It works offline on every device, and each result opens at the exact spot.

## Scope
**In scope:**

- A search field in the sidebar on Mac and at the top of the library on iPhone, with its own shortcut.
- Results grouped by kind (chapters, notes, world, ideas, comments, research), each with a snippet and the match highlighted.
- Opening a result jumps to the match.
- Case- and diacritic-insensitive matching; a query that matches a world name or alias also lists that entry first.
- Filters by kind and by work, shown only after a search returns results.
- An on-device full-text index (SQLite FTS5 in GRDB) built from the ChapterDoc cache and the notes, entries, ideas and research text, updated incrementally after each save.
- Searching the text of saved web pages and PDFs (intent 077) once research exists.
- Recent searches on the device.

**Out of scope:**

Replacing text (intent 073); meaning-based or AI search; any server-side search (the server never reads the manuscript format); system Spotlight indexing.

## Acceptance criteria
- [ ] Searching a word in the benchmark project of intent 070 returns its first results within the budget recorded there.
- [ ] A word that appears in a chapter, a book note, an entry and an idea is found in all four, grouped by kind.
- [ ] Searching "cafe" finds "café", and searching with a curly apostrophe finds text with a straight one.
- [ ] Search works with the device offline and returns the same results on Mac and iPhone after sync.
- [ ] A Japanese word inside a Japanese sentence is found.

## Notes
- FTS5's default tokenizer does not split Chinese or Japanese words. Use its trigram tokenizer, or pre-segment with NLTokenizer, for those scripts. Default from the architecture: RTL and CJK handled correctly but not tuned.
- ⌘F stays find-in-chapter (intent 073). Reason: the shortcut writers expect.
- No Spotlight. Reason: it would put manuscript text in a system index outside the app; revisit only if the first user asks.
- Tier: core.
- Depends on: intent 007, intent 009, intent 021, intent 035.
