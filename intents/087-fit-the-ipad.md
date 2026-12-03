---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Fit the iPad

## Goal
Make Carrel work properly on an iPad, with a layout made for its screen. The minimum OS already includes iPadOS 26 and the App Store purchase is universal, so an author with an iPad will expect it to be as good there as on the Mac.

## Scope
**In scope:**

- In regular width, the Mac layout: sidebar, editor and panel (intents 009 and 018).
- In compact width (narrow Split View or Slide Over), the iPhone layout.
- Hardware keyboard: the Mac shortcuts, listed in the ⌘-hold menu.
- Trackpad and mouse: hover peek on names (intent 023) and pointer effects.
- Several windows in Stage Manager, each with its own chapter.
- Apple Pencil Scribble in the editor, if intent 006's editor accepts it.
- Running the intent 006 checklist on one iPad, and recording the results here.

**Out of scope:**

Pencil drawing or handwriting notes; iPad-only features; widgets (intent 058).

## Acceptance criteria
- [ ] On an iPad in landscape, the sidebar, editor and chapter panel are all visible, as on the Mac.
- [ ] Resizing the window to a narrow width switches to the iPhone layout without losing the caret or unsaved text.
- [ ] Every Mac shortcut in intents 009, 018 and 020 works with an iPad keyboard.
- [ ] Two windows on two different chapters both save and sync correctly.
- [ ] The intent 006 checklist passes on the iPad, or its failures are listed here.

## Notes
- One app, adaptive layout, no separate iPad design. Reason: one developer, and SwiftUI adapts by size class.
- Tier: later.
- Depends on: intent 006, intent 009, intent 018.
