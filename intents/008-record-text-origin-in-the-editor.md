---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Record text origin in the editor

## Goal
From the first editor version, mark text the author did not type. That record cannot be rebuilt later. It feeds AI labelling and the authorship record, and it lets word goals ignore pasted text.

## Scope
**In scope:**

- `origin` values: `pasted.external`, `imported`, `dictated` (Carrel voice-note transcripts only), `ai` (with feature, model and request id), and `system.writingTools`.
- A transaction rule that strips `origin` from newly typed characters inside a marked span.
- Copy and paste inside Carrel keeps origin, using a custom clipboard type.
- The import committer sets `imported`.
- No API can relabel AI text as typed.
- A typed-words delta in the `stats` bridge message.

**Out of scope:**

the authorship view and report (intent 065); AI features themselves.

## Acceptance criteria
- [ ] Typing inside an AI span marks only the typed characters as typed. Tests cover insert, delete and replace.
- [ ] Pasting from another app gives `pasted.external`. Pasting within Carrel keeps the original origin.
- [ ] Origin survives save, reload and a two-copy merge.
- [ ] A test shows that no code path turns `ai` into typed.
- [ ] Pasting 500 words gives a typed-words delta of 0.

## Notes
- Scoped down from ai D10: dictation through the system keyboard counts as typed, because the WebView cannot reliably tell it apart (WebKit fires input events without composition events and has no dictation input type).
- Define the `origin` mark with `inclusive: false`, so the CRDT binding gives it expand `none` and newly typed characters are unmarked.
- Whether a Writing Tools rewrite arrives as `insertReplacementText` is unknown. The `system.writingTools` value needs a device test in intent 006.
- The authorship view is deferred to intent 065 because AI does not write chapter prose in v1.
- Tier: foundation.
- Depends on: intent 005.
- Research (reports in `docs/research/`): ai D10, AI-02 (recording parts), D15, D17; product D23.
