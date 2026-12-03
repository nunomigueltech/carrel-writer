---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Import EPUB and AO3 downloads

## Goal
Import generic EPUB files, and recognise the AO3 HTML and EPUB downloads of the author's own works. This is the legitimate way to "load stories the user owns" from AO3.

## Scope
**In scope:**

- Generic EPUB: spine and nav.
- AO3 detection: `#preface`, `dl.tags`, `h2.heading`, `#endnotesN`, `#afterword`.
- Work metadata, tags, chapters, and beginning and end notes become chapter notes.

**Out of scope:**

any fetch from archiveofourown.org.

## Acceptance criteria
- [ ] An AO3 HTML download of a multi-chapter work imports with chapter titles, notes, summary and tags.
- [ ] The same work as EPUB gives the same result.
- [ ] A non-AO3 EPUB imports chapters from its nav.
- [ ] A test shows the app makes no network requests to AO3.

## Notes
- No automated AO3 access. Reason: there is no public API, and the terms forbid it (interop D10).
- Fixtures are saved files, not live downloads. AO3 was offline from 29 Oct to 15 Nov 2026 after a security incident, and some features stayed off afterwards. Check with the first user that downloads work before relying on them.
- Tier: later.
- Depends on: intent 010.
- Research (reports in `docs/research/`): interop L2, D10.
