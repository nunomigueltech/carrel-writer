---
status: pending
updated: 2026-12-03
owner: ""
area: capture
---

# Record voice notes with on-device transcription

## Goal
Record spoken ideas on iPhone and Mac. The audio is kept, and the device transcribes it with no network. Voice notes are labelled "Voice note", not AI, and work with AI off.

## Scope
**In scope:**

- A record UI and playback.
- AAC mono at about 32 kbps.
- SpeechTranscriber, with DictationTranscriber as the fallback.
- World names passed as contextual strings.
- An editable transcript with the `dictated` origin.
- Language follows the system, with an override.
- The voice variant of the App Intent and the Action button.
- Audio synced through intent 016.
- An optional "auto-delete audio after 90 days" setting, off by default.

**Out of scope:**

hosted transcription; AI summarising or filing (intent 066); the watch (intent 068).

## Acceptance criteria
- [ ] A 3-minute note transcribes fully in airplane mode.
- [ ] The audio stays playable, including on the other device.
- [ ] On an unsupported device, the note saves as audio with "transcript unavailable" and no error.
- [ ] No UI string says "AI".
- [ ] A name from the world dictionary transcribes correctly in 4 of 5 test recordings (target).

## Notes
- Default retention: keep audio until the author deletes it.
- SpeechAnalyzer's device and locale requirements are unverified.
- Tier: core.
- Depends on: intent 035, intent 036, intent 016, intent 008.
- Research (reports in `docs/research/`): product P18, D21; ai AI-13, D15; data C7, D11, open Q4.
