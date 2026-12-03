---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Deliver the latest book to an Android e-reader

## Goal
Let the author pick up her e-reader and find the current version of her book already there. She signs in once on the device. After that, every change she makes on Mac or iPhone arrives by itself, with no export, no send and no file to manage.

## Scope
**In scope:**

- The Mac and iPhone apps publish a fresh reading copy (EPUB, from intent 033) to private storage after writing pauses, for each work the author has switched this on for.
- An Android app, read-only, for e-ink devices:
  - sign-in once by email code;
  - a shelf of the author's works;
  - background refresh over Wi-Fi, and a refresh when the app opens;
  - reading with chapter navigation, font size and margins;
  - the reading position kept across updates, by chapter and paragraph;
  - an e-ink interface: no animation, tap to turn pages, black and white.
- Offline reading of the last copy received.
- One switch per work in the Mac and iPhone apps: "Keep my e-reader up to date".

**Out of scope:**

editing, comments or highlights on the e-reader; Kindle and Kobo devices, which cannot run apps (they keep the manual send in intent 033); a public store listing beyond what the first user needs to install it.

## Acceptance criteria
- [ ] After sign-in, a chapter edited on the Mac appears on the e-reader within a few minutes, with no action on either device.
- [ ] Reopening the book after an update returns to the same paragraph.
- [ ] The last received copy opens with Wi-Fi off.
- [ ] Only the signed-in author can fetch her reading copies; access goes through row-level security.
- [ ] The app is usable on a Boox-class e-ink screen: no animation, no colour dependence, page turns by tap.
- [ ] Turning the switch off removes the reading copy from the server.

## Notes
- The owner chose a seamless experience over the manual send. This replaces the earlier recommendation to rely on EPUB export alone.
- Reading copies are built on the author's own devices, because the server never reads the manuscript format. The e-reader therefore shows the book as of the last time a Mac or iPhone was online.
- Suggested build: Kotlin with the Readium toolkit. No Swift code is ported.
- Assumes an Android-based e-ink reader. Confirm the first user's model before starting; a Kindle or Kobo cannot run this app.
- Tier: stretch.
- Depends on: intent 014, intent 016, intent 033.
- Research (reports in `docs/research/`): client D7, S2, S3; data S3; interop D11, S1.
