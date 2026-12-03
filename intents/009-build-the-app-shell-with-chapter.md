---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Build the app shell with chapter sidebar and autosave

## Goal
Build the first usable app on Mac and iPhone. Chapters sit in an always-visible sidebar, like the first user's Google Docs tabs. Every change is saved automatically, and a save-status label tells the truth.

## Scope
**In scope:**

- On Mac, a three-pane `NavigationSplitView` with a placeholder right panel.
- On iPhone, Library → Work → Chapters → Editor.
- Create a work (with its implicit World). Add, rename, reorder and delete chapters.
- Scene-break sub-rows in the sidebar.
- Autosave from bridge changes, plus on background and quit.
- Live word count for the chapter and the selection.
- A status label: "Saved", "Saved on this Mac · Offline", "Syncing…", "Synced". ⌘S flashes "Saved".
- Menus and shortcuts.
- Accessibility baseline: Dynamic Type, VoiceOver labels, a full keyboard path, and respect for Reduce Motion and Increase Contrast.

**Out of scope:**

the chapter panel (intent 018); focus mode and themes (intent 020); sync (intent 015).

## Acceptance criteria
- [ ] On both platforms, the first user can create a work with three chapters and write in them.
- [ ] Force-quitting within 2 s of typing loses at most 1 s of input.
- [ ] Switching chapters takes under 300 ms on the first user's iPhone with a 10k-word chapter.
- [ ] VoiceOver can operate the sidebar and the editor, and the largest Dynamic Type size clips no controls.
- [ ] Arabic and Japanese test chapters render and count correctly.
- [ ] The first user confirms on TestFlight builds for both platforms.

## Notes
- Single-line fields may use SwiftUI controls. All rich text uses the editor bundle. Reason: one editor, one format.
- Tier: foundation.
- Depends on: intent 006, intent 007.
- Research (reports in `docs/research/`): client F7; product P02, P03, P04, P27, D11, D27, D34; data D4.
