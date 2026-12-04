---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Heal sync quietly

## Goal
Sync should never need the author's attention. The app notices when sync is stuck, repairs it by itself, and tells her only when her work could be at risk. She should never have to sign out and in, reinstall, or wonder whether her iPhone has the latest chapter.

## Scope
**In scope:**

- Detection, on the device:
  - local changes waiting longer than a set time while the network is available;
  - repeated push or pull failures;
  - a document that fails to load, or a chunk that fails its hash check (intent 007);
  - a new device whose first download stopped part-way;
  - files (intent 016) that keep failing to upload.
- Repairs, tried in order, each only if the one before did not help:
  - retry with back-off;
  - pull again from the start of the document (full resync, intent 015);
  - upload every local change again, which is safe because the server deduplicates by change hash;
  - rebuild derived indexes from the documents;
  - download the document again from the latest snapshot, keeping and re-applying local changes.
- Local changes that have not reached the server are never deleted by a repair.
- If unsynced work is still waiting after the set time, one plain message (intent 084) with one action.
- A record of detections and repairs on the device, holding no text, available to feedback reports (intent 090).

**Out of scope:**

The wording of messages (intent 084); server-side monitoring (intent 091); crash reporting (intent 090); different app versions (intent 082).

## Acceptance criteria
- [ ] A test that corrupts a stored chunk ends with the document repaired from the server and every local change present.
- [ ] A test that cuts the first download off at 50% resumes and completes without the author doing anything.
- [ ] Twenty failed pushes in a row lead to a full resync, after which the pending changes reach the server.
- [ ] No message is shown for any problem that a repair fixed.
- [ ] A message is shown, once, when local work has been unsynced for longer than the set time while online.

## Notes
- Default threshold for telling the author: 24 hours of unsynced work while online. Reason: shorter gaps are normal and fix themselves.
- Repairs never ask for confirmation. Reason: if the app can decide, it does not ask.
- Tier: core.
- Depends on: intent 015, intent 016.
