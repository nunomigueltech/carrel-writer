---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Run an accessibility pass

## Goal
Check the whole app on real devices for people who use larger text, VoiceOver, Voice Control, the keyboard alone or reduced motion, and fix what fails. Intent 001's PR checklist and intent 009's baseline cover each change as it is made, but nobody checks the app as a whole.

## Scope
**In scope:**

- A pass over every shipped screen on Mac and iPhone:
  - VoiceOver, including what is announced while typing, deleting and moving through the editor web view;
  - Voice Control;
  - Full Keyboard Access on iPhone and keyboard-only use on Mac;
  - Dynamic Type up to the largest accessibility size;
  - Increase Contrast, Reduce Motion and Reduce Transparency;
  - no meaning carried by colour alone (status dots, name highlights, the goal ring).
- A findings list written into this intent, each with the screen, the problem and the fix.
- Fixing every finding that blocks a task; filing a new intent for any that needs more than a small change.
- Filling in the App Store accessibility answers for the app from the results.
- A repeat of the pass before public launch.

**Out of scope:**

Per-change checks (intent 001's PR template); the iPad (intent 087); read aloud (intent 088).

## Acceptance criteria
- [ ] A VoiceOver user can create a work, write a paragraph, add a world entry and file an idea without sighted help, on Mac and iPhone.
- [ ] At the largest text size no control is cut off or overlapping on iPhone.
- [ ] Every action in the app can be done from the keyboard on Mac.
- [ ] Every finding is either fixed or has its own intent.

## Notes
- Known editor risks from intent 006 (Safari may not announce deletions in script-managed editable areas) are tested first.
- Tier: core.
- Depends on: intent 009, intent 018, intent 021, intent 023, intent 035.
