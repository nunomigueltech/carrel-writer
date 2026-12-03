---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Detect world names in text

## Goal
Build one Swift name matcher that follows the product matching rules. It feeds editor highlighting, the "Appears in" index, spelling ignore lists, AI context and inbox filing.

## Scope
**In scope:**

- Tokenizer-boundary matching behind a protocol: NLTokenizer on Apple platforms, a simple Unicode fallback on Linux.
- Possessives and regular plurals.
- Automatic case sensitivity for single names that are dictionary words, with an override.
- Normalisation of apostrophes and diacritics.
- Longest match wins; ambiguous mentions are marked as such.
- Exclusions and per-occurrence "not a mention".
- Incremental matching per changed paragraph, with ranges returned to the editor asynchronously.
- A background index across all chapters and notes.
- A shared test corpus in `schema/`.

**Out of scope:**

decorations and peek (intent 023); suggestions of names not yet added (intent 024).

## Acceptance criteria
- [ ] The corpus passes: Will/will, May at sentence start, Lina/Li Na/Na, Atz'trajan with either apostrophe, Zoë/Zoe, Wolf's and Wolves.
- [ ] Re-matching after a keystroke in a 10k-word chapter with 500 entries takes under 16 ms on an M1 or a recent iPhone.
- [ ] A full scan of a 150k-word work runs in the background without blocking typing.
- [ ] Typing never waits on the matcher.

## Notes
- A single Swift implementation (rejecting client's TypeScript matcher). Reason: one behaviour everywhere.
- Parity baselines, not selling points: Novelcrafter already has a per-entry exclusions list and a case-sensitive toggle, and LegendKeeper underlines only the first match and prefers the longest. Novelcrafter's docs say nothing about possessives, so do not claim it lacks them. Other apps detect names too (Novelcrafter, LivingWriter, Sudowrite in its draft tool, LegendKeeper). What stays open is native, offline, forgiving matching with clean prose and automatic handling of names that are common words.
- If intent 006 measures the bridge as too slow, port the matcher to TypeScript and test it against the same corpus.
- Tier: core.
- Depends on: intent 021, intent 006.
- Research (reports in `docs/research/`): product P09, D14; client C3 (incremental matching).
