---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Listen to a chapter read aloud

## Goal
Let the author hear a chapter read back to her by the device. Listening catches clumsy sentences, repeated words and bad rhythm that the eye skips. It uses the system's on-device voices, so it is not AI and works with AI off.

## Scope
**In scope:**

- "Read aloud" from the start of the chapter or from the caret, with play, pause, back a sentence and forward a sentence.
- The sentence being read is highlighted as a decoration, and the view follows it.
- Speed and voice, chosen from the voices installed on the device; changing them works mid-chapter.
- Continuing into the next chapter, optional.
- On iPhone, playback continues with the screen locked, with Lock Screen controls.
- An optional "Pronounced" line in an entry's More section (intent 021), used when the voice reads that name.
- Scene breaks read as a short pause; footnotes skipped.

**Out of scope:**

Exporting audio or an audiobook; hosted or AI voices; dictation (intent 037).

## Acceptance criteria
- [ ] Starting from the caret reads from that sentence, highlights it, and moves the highlight sentence by sentence.
- [ ] A name with a "Pronounced" line is read that way; without one, the voice's own guess is used.
- [ ] Locking the iPhone keeps playback going, and the Lock Screen controls pause and resume it.
- [ ] Read aloud works with the device offline and with AI switched off.
- [ ] Editing the chapter while it is being read does not crash or lose the edit; reading continues from the next sentence.

## Notes
- System speech (AVSpeechSynthesizer) only. Reason: on-device, free, offline and not AI, so it needs no gate (intent 042).
- "Pronounced" stays behind More and is never asked for. Reason: entries start as one field.
- Tier: later.
- Depends on: intent 009, intent 021.
