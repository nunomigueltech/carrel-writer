---
status: pending
updated: 2026-12-03
owner: ""
area: capture
---

# Capture voice notes on Apple Watch

## Goal
One-tap idea recording from the wrist. The recording arrives in the inbox with a transcript once the iPhone receives it.

## Scope
**In scope:**

- A watchOS 26 companion app with a large Record button (a custom `AVAudioRecorder` session).
- A complication or Control, and a "Record idea" App Shortcut. The Action button runs it through a Shortcut, because third-party Action-button bindings on watchOS are limited to workout and dive intents.
- `WCSession.transferFile` to the iPhone.
- Transcription on the iPhone (intent 037).

**Out of scope:**

reading or editing on the watch; direct upload from the watch; transcription on the watch; a CRDT on the watch.

## Acceptance criteria
- [ ] Recording starts from the complication within 2 taps.
- [ ] The Action button, through the Shortcut, launches into recording within 2 presses.
- [ ] A clip recorded with the phone out of reach is delivered later.
- [ ] It lands in the inbox with a transcript.
- [ ] Tested on paired hardware (the simulator cannot test file transfer).

## Notes
- The phone-only hand-off is chosen over data D11's direct upload. Reason: the watch needs no sign-in or backend code.
- SpeechTranscriber does not run on watchOS.
- A watchOS 26.5 Action-button regression has been reported. Test on current watchOS.
- Tier: stretch.
- Depends on: intent 037, intent 002.
- Research (reports in `docs/research/`): client S1, D8; data S2, D11; product P35, D20; ai D15.
