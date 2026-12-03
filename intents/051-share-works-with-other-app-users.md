---
status: pending
updated: 2026-12-03
owner: ""
area: collab
---

# Share works with other app users

## Goal
Invite another Carrel user by link or email as a reader or commenter. The shared work shows up on a "Shared with me" shelf in their library.

## Scope
**In scope:**

- A `work_members` table with roles and RLS at document granularity:
  - reader: pull only;
  - commenter: push to the comments document only.
- Invitations by token link or email, accepted after sign-in.
- The "Shared with me" shelf.
- Revoke.

**Out of scope:**

the editor and suggester roles (intent 053); live presence (the held real-time co-editing proposal).

## Acceptance criteria
- [ ] A recipient sees the work after accepting.
- [ ] RLS tests: a reader cannot push anything, and a commenter can push only to the comments document.
- [ ] Revoking removes the work on the recipient's next sync.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: later.
- Depends on: intent 015, intent 028.
- Research (reports in `docs/research/`): data L1, D8; product P34 ("Shared with me").
