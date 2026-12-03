---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Highlight world names and peek at entries

## Goal
Show known names quietly in the prose, so the author can glance at an entry without leaving the sentence.

## Scope
**In scope:**

- A dotted underline in a low-contrast tint of the entry's kind colour, drawn as a decoration.
- A ⌘⇧W toggle. Highlights are off in focus mode and in print.
- Not highlighting the word being typed.
- On Mac, a native peek popover after about 500 ms of hover, positioned from coordinates sent over the bridge; ⌘-click opens the entry.
- On iPhone, a world chip in the accessory bar when the caret is inside a name, plus "Peek" in the edit menu.
- A picker for ambiguous mentions.
- A VoiceOver way to jump between names.

**Out of scope:**

a first-mention-only option (follow-up if noisy).

## Acceptance criteria
- [ ] Highlights never change text colour or layout metrics.
- [ ] Decorations add under 2 ms per keystroke with 500 entries.
- [ ] The peek opens within 100 ms of the hover delay and dismisses on mouse-out or Esc.
- [ ] On iPhone, a tap still places the caret.
- [ ] VoiceOver can move between world names.

## Notes
- A custom VoiceOver rotor over WKWebView content is unverified. Fall back to ARIA links.
- LegendKeeper underlines only the first occurrence of a name, which is prior art for the first-mention option.
- Tier: core.
- Depends on: intent 022.
- Research (reports in `docs/research/`): product P10, D13, D34; client C3.
