---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Run the on-device editor go/no-go spike

## Goal
Host the bundle in a WKWebView (`CarrelEditorHost`) on macOS and iOS, and test it on the first user's devices against fixed criteria. The outcome is a written decision: keep the WebView, or fall back to TextKit 2.

## Scope
**In scope:**

- A SwiftUI `ChapterEditor` wrapping one reused WKWebView.
- The bundle loaded through a custom URL scheme.
- Keyboard avoidance and a keyboard accessory bar slot on iOS.
- Measurements: WASM load time, memory, and bridge round-trip time.
- A results checklist written into the intent.

**Out of scope:**

persistence (intent 007); the app shell (intent 009).

## Acceptance criteria
each item below is recorded as pass, or as a documented acceptable issue, on the first user's iPhone and Mac.
- [ ] Typing in the 10k-word chapter shows no visible lag on an iPhone 12-class device, with measured latency.
- [ ] Cold-opening that chapter takes under 500 ms.
- [ ] Autocorrect and the predictive bar work, and autocorrect does not rewrite invented names (or a mitigation is recorded).
- [ ] Dictation inserts text correctly, and Japanese IME composes correctly.
- [ ] VoiceOver can read and edit.
- [ ] Pasting from Google Docs keeps em and strong.
- [ ] ⌘Z and shake-to-undo behave.
- [ ] Writing Tools can be disabled in the WebView.
- [ ] Mention ranges for a 2,000-character paragraph make a bridge round trip in under 10 ms.
- [ ] The verdict is written.

## Notes
- Fallback is TextKit 2 per chapter, using the same ChapterDoc schema. The CRDT then moves to Swift (automerge-swift splice and marks), and a new intent is filed. The web reader still uses the ProseMirror bundle in read-only mode.
- Prefer one engine on both platforms. Reason: avoids two editors for one developer.
- Tier: foundation.
- Depends on: intent 002, intent 005.
- Research (reports in `docs/research/`): client F5, D3; data F1 (device numbers); ai AI-10, D17 (Writing Tools, autocorrect); product D13, D16 (accessory bar, caret chip), D34.
