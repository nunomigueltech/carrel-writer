---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Add focus mode, themes and fonts

## Goal
Provide the distraction-free writing surface the owner asked for, and the comfort settings writers expect. All themes are free.

## Scope
**In scope:**

- Focus mode (⌘⇧F), which hides the sidebar, panel and toolbar, with optional dimming of other paragraphs.
- Typewriter scrolling.
- Themes: Light, Sepia, Dark and System.
- Fonts: New York, SF Pro, a draft face, Atkinson Hyperlegible and OpenDyslexic.
- Line width, line spacing and paragraph spacing.
- An optional session word counter.

**Out of scope:**

user-made themes; export styling.

## Acceptance criteria
- [ ] One shortcut or tap enters and leaves focus mode on both platforms.
- [ ] Typewriter mode keeps the caret line vertically fixed.
- [ ] All themes pass WCAG AA for body text and highlights.
- [ ] Font choice applies on both platforms and syncs.
- [ ] The settings are remembered per device where that makes sense.

## Notes
- Check the font licences (both fonts are believed to be under the SIL Open Font License) [unverified].
- Tier: core.
- Depends on: intent 009.
- Research (reports in `docs/research/`): product P14, D17, D34 items 7–8; client C1.
