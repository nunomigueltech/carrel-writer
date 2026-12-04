---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Say problems in plain words

## Goal
Every problem the author can meet is told in one calm sentence with one thing she can do. No error codes, no jargon, no alerts for things the app can fix by itself. This keeps the promise that nothing technical is shown unless it is necessary.

## Scope
**In scope:**

- One table of every message the author can see about sync, storage, backup, sign-in, import, export and AI, each with its sentence, its single action and where it appears.
- Rules for the table:
  - one sentence, plain words, no blame;
  - one action, or none if nothing is needed;
  - no codes, file paths, or words such as server, database, token or cache;
  - say what is safe ("Your writing is saved on this iPhone").
- Three ways to show a message, from quietest up: the save-status label (intent 009), a small banner that goes away, and an alert only when work is at risk.
- Technical details of each problem are recorded on the device for feedback reports (intent 090), and never shown on the message.
- Rewriting the messages that intents 009, 013, 015, 030 and 041 already define to follow the table.
- A check in CI that every user-visible error goes through the table.

**Out of scope:**

Repairing sync (intent 083); messages for app version mismatches, which follow this table but are owned by intent 082; translation into other languages.

## Acceptance criteria
- [ ] Every user-visible error in the app comes from the message table, and CI fails on one that does not.
- [ ] No message contains an error code, file path or any word on the banned list.
- [ ] A full device, a lost backup folder, an expired sign-in and an offline device each show one sentence and at most one action.
- [ ] The first user reads every message in the table and can say what each asks her to do.

## Notes
- The status label stays the main channel. Reason: most states need no interruption.
- Tier: core.
- Depends on: intent 009.
