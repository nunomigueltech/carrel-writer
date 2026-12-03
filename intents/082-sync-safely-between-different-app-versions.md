---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Sync safely between different app versions

## Goal
When one of the author's devices runs a newer version of Carrel than another, nothing breaks and nothing is lost. App updates reach a Mac and an iPhone days apart, and a newer app may write content the older one does not understand. The older app must keep that content safe and simply ask to be updated.

## Scope
**In scope:**

- Every document records the lowest schema version (intent 003's `schemaVersion`) able to edit it.
- An older app that receives changes needing a newer schema stores and syncs them untouched, and never strips nodes, marks or fields it does not know.
- That older app opens an affected chapter or note read-only, with one line: "Update Carrel to edit this chapter", and a button to the App Store.
- Unaffected chapters and notes stay fully editable.
- A protocol version on the sync calls (intent 015). The server can set a minimum app version for sync, and an app below it keeps working locally and shows the same one-line update message.
- Golden fixtures: documents written with a future schema version, read by the current reader.

**Out of scope:**

Migrating old documents forward (intent 003's migration hook); the wording rules for messages (intent 084); forcing updates for any other reason.

## Acceptance criteria
- [ ] A chapter containing an unknown node type opens read-only in the older app, and after the older app syncs, the newer app still has the node unchanged.
- [ ] Edits the older app makes to other chapters during that time sync normally.
- [ ] Raising the server's minimum version stops sync on an older test build without losing any local edits, which upload after it is updated.
- [ ] The update message appears once per chapter view and names no version numbers.

## Notes
- Read-only, not "edit and hope". Reason: an editor that does not know a node could damage it on save.
- No version numbers in the message. Reason: nothing technical unless necessary.
- Tier: core.
- Depends on: intent 003, intent 007, intent 015.
