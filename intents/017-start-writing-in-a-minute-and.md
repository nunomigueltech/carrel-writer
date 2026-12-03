---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Start writing in a minute and resume where you left off

## Goal
A new user should be typing within 60 seconds, with no account, form or tour first. A returning user should land on the exact chapter and caret where they stopped, with a one-line reminder of last time.

## Scope
**In scope:**

- A welcome screen with "Start writing" and "Bring in a Google Doc". The second button opens file import until intent 030 ships.
- "Start writing" creates an "Untitled" work with a "Chapter 1" and puts the caret in it.
- Three one-time contextual tips.
- Help ▸ Open sample story.
- The promise "Your words are yours. We never train on your writing." at onboarding and in Settings.
- Per-device restore of chapter, scroll position and caret.
- A "Last time: 640 words in Ch 7 · 2 to-dos waiting" strip.

**Out of scope:**

import mapping (intent 010, intent 030); the sign-in prompt (intent 014); tours.

## Acceptance criteria
- [ ] In a usability test, the first user goes from first launch to the first typed character in under 60 s.
- [ ] No account is needed to write.
- [ ] Each tip shows at most once and can be dismissed.
- [ ] The sample story opens. Once intent 023 ships, its world names are highlighted.
- [ ] A relaunch restores the chapter and caret.
- [ ] The strip hides once typing starts.

## Notes
- There is no sample project by default.
- The promise wording gets a legal review before public launch (non-blocking owner question).
- Tier: core.
- Depends on: intent 009, intent 013.
- Research (reports in `docs/research/`): product P25, P37, D33, D35, D39.
