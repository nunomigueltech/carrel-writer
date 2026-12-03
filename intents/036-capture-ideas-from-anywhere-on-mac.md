---
status: pending
updated: 2026-12-03
owner: ""
area: capture
---

# Capture ideas from anywhere on Mac and iPhone

## Goal
Capture an idea in seconds without opening the app: a global hotkey on Mac; the Action button, Control Center, Lock Screen, Siri, Shortcuts or the share sheet on iPhone.

## Scope
**In scope:**

- On Mac:
  - a menu bar extra;
  - a configurable global hotkey (default ⌃⌥Space) opening a floating panel;
  - Return saves and returns focus, ⌘Return saves and opens, Esc cancels.
- On iPhone:
  - a "New Idea" App Intent (text, plus a voice variant switched on by intent 037);
  - Control Center and Lock Screen controls, built as a `ControlWidget` in a widget extension that wraps the intent (one shared ControlWidget can also give a Mac Control Center or menu bar capture button);
  - a share extension for text, URLs and images, keeping the source URL.
- In-app "+".

**Out of scope:**

widgets (intent 058); the watch (intent 068); the Services menu.

## Acceptance criteria
- [ ] The hotkey opens the panel over a full-screen app, and Return saves to the inbox.
- [ ] The hotkey can be changed or disabled.
- [ ] Capture takes 2 taps or fewer from the iPhone home screen or the Action button.
- [ ] Text shared from Safari lands with its URL.
- [ ] The control works from the Lock Screen.

## Notes
no extra decisions beyond `docs/architecture.md`.
- The Action button exists only on newer iPhones (15 Pro and later, not re-checked). It can run a control or a shortcut.
- Tier: core.
- Depends on: intent 035.
- Research (reports in `docs/research/`): product P16, P17, D20; client C8; interop L7 (inbox and share parts), D11.
