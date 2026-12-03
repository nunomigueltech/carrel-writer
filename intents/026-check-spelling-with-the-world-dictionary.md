---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Check spelling with the world dictionary

## Goal
Check spelling on the device without flagging invented names, places or dialect words. This is not an AI feature, so it is always on.

## Scope
**In scope:**

- WebKit's spellcheck is off in the editor.
- Swift's `NSSpellChecker` or `UITextChecker` checks changed paragraphs, with world names and aliases ignored and a per-project dictionary.
- Misspellings are drawn as decorations.
- Suggestions appear in the Mac context menu and the iPhone edit menu.
- "Add to project dictionary".
- The ignore list updates live when entries change.

**Out of scope:**

grammar (intent 054); AI proofreading (intent 047).

## Acceptance criteria
- [ ] A new character name stops being underlined within 1 s of saving its entry.
- [ ] Project words never reach the system's learned dictionary.
- [ ] Spelling works offline and with AI off.
- [ ] Writing Tools does not appear in the editor.

## Notes
- ai D11 assumed native text views. WKWebView cannot take per-document ignored words [unverified], hence this design.
- If intent 006 chooses TextKit 2, use the native `setIgnoredWords` instead.
- iOS keyboard autocorrect is separate; see intent 006's findings.
- Tier: core.
- Depends on: intent 022, intent 006.
- Research (reports in `docs/research/`): ai AI-10, D11, D17.
