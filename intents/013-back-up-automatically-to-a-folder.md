---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Back up automatically to a folder you choose

## Goal
Build one user-owned backup design, replacing three proposals. The app keeps a live Markdown mirror plus rotating archive snapshots in a folder the author picks, and a Settings ▸ Backups page makes that safety net visible. This answers the first user's fear about losing files, independent of any server.

## Scope
**In scope:**

- A folder picker with a security-scoped bookmark. The default is iCloud Drive / `Carrel Backups`.
- The mirror: `<Work>/NN Chapter.md`, plus notes and entries, updated within 60 s of edits. Deleted chapters move to `_deleted/`.
- Snapshots: a `.carrel` archive hourly while editing (keep 24) and daily (keep 30), plus a copy in the app container.
- The Backups page:
  - a snapshot list;
  - last backup time;
  - "Open folder";
  - restore through intent 012;
  - "Export everything".
- "Last backup" in the save-status tooltip.
- A quiet warning when a backup fails.

**Out of scope:**

the server vault (intent 029); Dropbox or Google Drive APIs.

## Acceptance criteria
- [ ] The mirror updates within 60 s of an edit, and its Markdown matches the intent 011 golden output.
- [ ] Rotation keeps disk use bounded.
- [ ] Backups work offline.
- [ ] After a reinstall, the bookmark is restored or the author is asked again.
- [ ] On a Mac, a folder inside Dropbox works with no extra code.
- [ ] iOS behaviour with third-party providers is documented.
- [ ] A failure shows a non-nagging warning.

## Notes
- Dropbox and Google Drive are supported only by choosing a folder they sync. Reason: no OAuth to build or maintain.
- Background writes to third-party providers on iOS may fail [unverified; no source covers it, so it needs a device test]. That is why iCloud Drive is the default.
- Bookmarks are not stable. Re-prompt when resolution fails, retry an empty directory listing once (a file provider can return an empty first listing), and test after a reboot.
- Tier: foundation.
- Depends on: intent 009, intent 011, intent 012.
- Research (reports in `docs/research/`): client F9, D4; data C4, D5, D13; interop C8, D11; product P38, D27, D37.
