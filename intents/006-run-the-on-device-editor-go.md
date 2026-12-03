---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Run the on-device editor go/no-go spike

## Goal
Host the bundle in a WKWebView (`CarrelEditorHost`) on macOS and iOS, and test it on the first user's devices against fixed criteria. The outcome is a written decision: keep the WebView, or fall back to TextKit (2, or 1; see the notes).

## Scope
**In scope:**

- A SwiftUI `ChapterEditor` wrapping one reused WKWebView.
- The bundle loaded through a custom URL scheme.
- Keyboard avoidance and a keyboard accessory bar slot on iOS.
- Measurements: WASM load time, peak WebContent memory, and bridge round-trip time.
- A results checklist written into the intent.

**Out of scope:**

persistence (intent 007); the app shell (intent 009).

## Acceptance criteria
each item below is recorded as pass, or as a documented acceptable issue, on the first user's iPhone and Mac.
- [ ] Typing in the 10k-word chapter shows no visible lag on an iPhone 12-class device, with measured latency.
- [ ] Cold-opening that chapter takes under 500 ms.
- [ ] Autocorrect and the predictive bar work, and autocorrect does not rewrite invented names (or a mitigation is recorded).
- [ ] Dictation inserts text correctly, and Japanese IME composes correctly.
- [ ] VoiceOver can read and edit, and announces deletions.
- [ ] Pasting from Google Docs keeps em and strong.
- [ ] ⌘Z and shake-to-undo behave.
- [ ] Writing Tools can be disabled in the WebView, and the entry disappears from the selection menu on macOS 26 and iOS 26. Record whether a Writing Tools rewrite (when allowed) arrives as `insertReplacementText`, for intent 008.
- [ ] Peak WebContent memory is recorded for document load, a 30-minute editing session and a reload, on the oldest target iPhone.
- [ ] WebContent process termination is recovered without data loss, using the WKWebView termination callback and a reload from the Swift store.
- [ ] Mention ranges for a 2,000-character paragraph make a bridge round trip in under 10 ms.
- [ ] The verdict is written.

## Notes
- Fallback is TextKit per chapter, using the same ChapterDoc schema. TextKit 2 has a history of long-document height and scrolling bugs, and the Bear team chose TextKit 1 for its 2026 editor, so consider both. The CRDT then moves to Swift (splice, marks and blocks; automerge-swift needs its unreleased PR 249 for blocks), and a new intent is filed. The web reader still uses the ProseMirror bundle in read-only mode.
- Prefer one engine on both platforms. Reason: avoids two editors for one developer.
- The precedent for a web editor in a native shell is weak. Bear, Craft and Day One use native editors, and Notion is moving its editor to native. Keep the gate strict.
- Known WebKit risks to test: dictation fires input events without composition events and cannot be told apart from typing; iOS commits an IME composition when the selection changes; Safari may not announce deletions in script-managed editable areas; wasm memory on iOS is limited by jetsam.
- On iOS 27.2 a system "Siri AI" item can appear in the selection menu even with Writing Tools off. Carrel cannot remove it (intent 042).
- Tier: foundation.
- Depends on: intent 002, intent 005.
- Research (reports in `docs/research/`): client F5, D3; data F1 (device numbers); ai AI-10, D17 (Writing Tools, autocorrect); product D13, D16 (accessory bar, caret chip), D34.
