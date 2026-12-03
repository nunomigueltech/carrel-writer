---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Export EPUB and send it to an e-reader

## Goal
Produce valid, accessible EPUB 3 for stores and readers, styled to work on e-ink. Add one-tap ways to get it onto the first user's e-reader. This is the filed part of the Android e-reader ask; an app is held in the held Android reader app proposal.

## Scope
**In scope:**

- Reflowable EPUB 3 with a nav document, a spine per chapter, a cover, a title page, front and back matter, images and scene breaks rendered per preset.
- EPUB Accessibility 1.1 metadata.
- An e-ink-friendly stylesheet (high contrast, no colour).
- Send actions: the share sheet (Kindle app, Boox app, Books), Send to Kindle email, and Save to Files into `Dropbox/Apps/Rakuten Kobo`. Carrel builds no direct Boox or Kobo integration.
- Model-specific help text, written after recording the first user's e-reader model.
- EPUBCheck pinned to 5.4.0 in CI. Linux CI needs a Java runtime for it, and Apple validates against the latest release, so bump the pin when a new one ships.

**Out of scope:**

fixed layout; KPF and MOBI; DRM; an OPDS feed (in the held Android reader app proposal's options).

## Acceptance criteria
- [ ] EPUBCheck reports 0 errors on the fixture in CI.
- [ ] The book opens and navigates by chapter in Apple Books, the Kindle app via Send to Kindle, and a Boox or KOReader device (manual).
- [ ] Accessibility metadata is present.
- [ ] Excluded chapters are absent, and the TOC matches.
- [ ] The first user gets a manuscript onto their e-reader from one export action.

## Notes
- Send to Kindle takes EPUB (web upload up to 200 MB). By email the limit is 50 MB total, and the sender address must be on Amazon's approved list (up to 15 addresses), so the help must say "add your own address once". Warn above 50 MB. No public Send to Kindle API exists.
- BOOXDrop has no public API. It needs a Boox account and the Boox phone app or web page on the same network, so "Boox push" means the share sheet to Boox's iPhone app, or instructions for the BOOXDrop page.
- Kobo's Dropbox and Google Drive sync works only on Forma, Sage, Elipsa, Elipsa 2E and Libra Colour, and on Clara Colour and Clara BW only with an active Kobo Stack subscription. On other Kobos use USB or KOReader. The help text must name these models.
- Kobo accepts EPUB, DOCX and some other formats, but converts the others, so a validated EPUB gives the most control.
- Tier: core.
- Depends on: intent 011.
- Research (reports in `docs/research/`): interop C5, D5, D11; client C6, C7, D7.
