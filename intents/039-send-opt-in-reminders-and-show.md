---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Send opt-in reminders and show What's New

## Goal
Send only the notifications the writer asked for, in a warm tone. Show platform updates in the app, never as a push.

## Scope
**In scope:**

- Settings ▸ Notifications, with one switch per category.
- A goal-reminder offer after three writing days, at the time the writer usually writes.
- Local reminders only on planned writing days when the goal is not yet met.
- An opt-in weekly recap.
- A What's New sheet, once after a qualifying update, plus a Help page.
- What's New is fed from a versioned `changelog.json` served publicly, with an unseen marker.

**Out of scope:**

APNs (intent 052); marketing push; email digests.

## Acceptance criteria
- [ ] A fresh install sends no notifications until the writer opts in.
- [ ] Reminders fire with no network, never on rest or paused days, and never use loss wording.
- [ ] The changelog updates without an app release.
- [ ] What's New appears once per qualifying update.

## Notes
no extra decisions beyond `docs/architecture.md`.
- Tier: core.
- Depends on: intent 038.
- Research (reports in `docs/research/`): product P26, D32; data C8, D10.
