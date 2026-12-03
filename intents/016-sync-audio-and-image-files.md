---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Sync audio and image files

## Goal
Move content-addressed files (voice-note audio, entry images, imported images) between devices through private Supabase Storage. Documents reference these files by hash.

## Scope
**In scope:**

- A private bucket at `user_id/<hash>`.
- Resumable, quota-aware upload and download, using TUS resumable uploads (6 MB chunks, upload URLs last 24 h).
- Lazy download.
- Garbage collection after trash purge.

**Out of scope:**

sharing files with other users (intent 051).

## Acceptance criteria
- [ ] An image added on the Mac appears on the iPhone.
- [ ] An interrupted upload resumes.
- [ ] The same hash is uploaded only once.
- [ ] A deleted item's files are purged after 30 days.
- [ ] Captures made offline upload later.

## Notes
- Files are included in the vault (intent 029).
- Tier: foundation.
- Depends on: intent 015.
- Research (reports in `docs/research/`): data D2 (blob shelf), D11; client D4, D5 item 5.
