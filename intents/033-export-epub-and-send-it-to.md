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
- Send actions: the share sheet, Send to Kindle email, Boox push, and instructions for the Kobo Dropbox folder.

**Out of scope:**

fixed layout; KPF and MOBI; DRM; an OPDS feed (in the held Android reader app proposal's options).

## Acceptance criteria
- [ ] EPUBCheck reports 0 errors on the fixture in CI.
- [ ] The book opens and navigates by chapter in Apple Books, the Kindle app via Send to Kindle, and a Boox or KOReader device (manual).
- [ ] Accessibility metadata is present.
- [ ] Excluded chapters are absent, and the TOC matches.
- [ ] The first user gets a manuscript onto their e-reader from one export action.

## Notes
- Send to Kindle EPUB support, Boox push and Kobo details are unverified. Check before writing the instructions.
- Tier: core.
- Depends on: intent 011.
- Research (reports in `docs/research/`): interop C5, D5, D11; client C6, C7, D7.
