---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Import from Google Docs

## Goal
"Bring in a Google Doc" turns the first user's tabbed document into a work with one chapter per tab, keeping notes, comments and images. It runs entirely on the device, using the Google Picker and the Docs API with the non-sensitive `drive.file` scope.

## Scope
**In scope:**

- A Google Cloud project, OAuth clients and brand verification.
- The Picker flow (`trigger_onepick`) through `ASWebAuthenticationSession`. The spike's first question is which OAuth client type and redirect work with `trigger_onepick` on iOS and on macOS. Try the iOS client type with its reversed-client-ID redirect on both platforms first. On macOS the fallback is the system browser plus a loopback listener.
- `documents.get` with tabs, inline suggestions and comments included (`commentsViewMode`, generally available since 30 Sep 2026). Comments are read from the Docs API, not from Drive `comments.list`, whose anchors stay opaque.
- Mapping into the intent 010 tree:
  - top-level tabs become chapters;
  - child tabs become chapter notes by default, changeable in the preview;
  - headings, lists and footnotes are kept;
  - comments, with replies and resolved state, go to intent 028;
  - suggestions are accepted all or rejected all;
  - images are downloaded immediately;
  - the tab icon is kept.
- Tab ids are stored for intent 061.
- The token is discarded after import.

**Out of scope:**

refresh (intent 061); write-back; restricted scopes; Takeout.

## Acceptance criteria
- [ ] A fixture doc with 5 tabs, child tabs, comments (one resolved, one with replies), a suggestion, a footnote and an image imports with chapters in tab order, notes under the right chapter, anchored comments and the image present.
- [ ] Only `drive.file` is requested, and production shows no "unverified app" warning.
- [ ] No Google data or token passes through the backend.
- [ ] A copy of the first user's real document imports correctly, checked with them.
- [ ] A spike note records whether comments work under `drive.file`. If they do not, the `.docx` route (intent 031) is documented and used.

## Notes
- No two-way sync. Reason: fragile, weeks of work, and it anchors the product to Google.
- Default mapping: child tabs become notes. Confirm where the first user's notes live using her real document (non-blocking question).
- The Picker guide has no iOS or macOS section, and Google deprecates loopback redirects for iOS clients and no longer supports custom URI schemes (named for Android and Chrome apps), so the Picker on iOS and macOS is unverified. Spike it first. Fallback: "All tabs" `.docx` export plus intent 031.
- Comments are document-level in `Document.comments[]` and are matched to tabs through their anchor ranges (`Range.tabId`). Whether `drive.file` covers comments is documented as yes for the whole method but only a live call proves it.
- Docs allows up to three levels of nested tabs.
- Tier: core.
- Depends on: intent 010, intent 028.
- Research (reports in `docs/research/`): interop C1, D1, D2, open Q1, Q4; client C9; product D33.
