---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Sync documents between a user's devices

## Goal
Sync every document between a user's devices through Supabase, using append-only change chunks and a cursor pull. On sign-in, existing local work is uploaded. The first user's Mac and iPhone then always merge without losing words.

## Scope
**In scope:**

- Server:
  - tables `docs`, `doc_changes` (bytea, deduplicated by change hash) and `doc_snapshots` (in Storage);
  - a per-document access table, owner-only for now;
  - push and pull RPCs.
- A Realtime poke, debounced (for example at most one per minute per document, or on pause). Clients subscribe only while in the foreground.
- Push and pull stay PostgREST RPCs, not Edge Functions. Through Edge Functions the invocations would cost about $140 a month at 10,000 users.
- Client:
  - push pending changes and pull since a cursor;
  - background sync on iOS and macOS;
  - new devices bootstrap from a snapshot plus the tail;
  - compaction uploads, which never run after a partial load;
  - each chunk's hash is verified before it is applied, using the key scheme from intent 007;
  - full resync when the cursor expires;
  - sync state shown in the status label.
- The server never deletes chunks that the vault has not yet captured (flag set by intent 029).

**Out of scope:**

files (intent 016); other users (intent 051); live editing (the held real-time co-editing proposal).

## Acceptance criteria
- [ ] An end-to-end test: offline edits to the same chapter on an iPhone and a Mac merge with no lost text.
- [ ] Pushes are idempotent.
- [ ] A new device bootstraps from snapshot plus tail.
- [ ] The status label reflects the real state.
- [ ] The first user uses sync for a week with no lost text, checked against intent 013 backups.

## Notes
- A small sync loop the team writes itself. automerge-repo-swift is dormant, and the JS automerge-repo is not needed.
- Realtime on Pro includes 500 concurrent connections and 5M messages a month. With the spend cap on (the default), 500 connections is a hard limit. Turn the cap off before about 500 concurrent users. Realtime latency is not published and is unmeasured.
- No conflict copies, unless intent 004 chose the fallback.
- Tier: foundation.
- Depends on: intent 007, intent 014.
- Research (reports in `docs/research/`): data C1, D3, D4, §2; client F10, F11, D5; product D27.
