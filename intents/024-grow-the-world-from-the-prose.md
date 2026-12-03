---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Grow the world from the prose

## Goal
Make growing the world a one-gesture act from inside the text. Show where each entry appears, and quietly list names the author has used but not added.

## Scope
**In scope:**

- Select text, then ⌘E or "Add to World", and a popover with the name pre-filled.
- "Add as nickname of…".
- Rename everywhere, with an occurrence preview, confirmation and undo.
- An "Appears in" list on each entry, grouped by chapter and note, with snippets, jump-to-mention and a distribution bar.
- Last part: a "Names you've used" section at the bottom of the World list, showing capitalised non-dictionary words used 3 or more times, with Add and Ignore forever. It is never shown in the text.

**Out of scope:**

NLP noun highlighting; AI extraction.

## Acceptance criteria
- [ ] Selecting "Mara" and pressing ⌘E then Return creates the entry, and every occurrence highlights within 1 s.
- [ ] Rename replaces only the confirmed occurrences and can be undone.
- [ ] "Appears in" lists every chapter that mentions the entry and jumps to the mention.
- [ ] A name used three times appears in suggestions, sentence-initial common words do not, and an ignored name never returns.

## Notes
- "Highlight nouns" from the brief is narrowed to known entries plus this suggestion list. Reason: highlighting every noun is too noisy.
- Tier: core.
- Depends on: intent 022, intent 023.
- Research (reports in `docs/research/`): product P11, P12 ("Appears in"), P31, D15, D36.
