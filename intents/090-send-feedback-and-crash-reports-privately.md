---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Send feedback and crash reports privately

## Goal
Let the author send feedback from inside the app, and let the developer learn about crashes, without any of her manuscript ever leaving the device. A writer's work is private, and a bug report must never become a leak.

## Scope
**In scope:**

- Help ▸ Send Feedback on Mac and iPhone: a text box and Send. It works signed out.
- A diagnostics summary attached by default, which the author can see before sending and turn off: app version, OS, device model, counts of works, chapters and pending changes, sync state, and recent problem records (intents 083 and 084).
- The summary holds no manuscript text, titles, names, entry names, notes or file names.
- Feedback goes to a rate-limited Edge Function that stores it in a `feedback` table, with an email fallback when offline.
- Crash reports from Apple's own channels only: MetricKit diagnostics and the crash logs in Xcode Organizer.
- App logs mark any user content as private, so it never appears in system logs.

**Out of scope:**

Usage analytics or tracking of any kind; in-app chat support; screenshots attached to feedback; problem messages (intent 084).

## Acceptance criteria
- [ ] Sending feedback signed out stores it, with the diagnostics summary, in the `feedback` table.
- [ ] A test fills a project with known words and checks that none of them appear in the diagnostics summary or the app's logs.
- [ ] A forced crash on a TestFlight build appears in Xcode Organizer with a symbolicated stack.
- [ ] Turning the summary off sends only the typed text.

## Notes
- No third-party crash or analytics SDK. Reason: one fewer vendor, and no route for text to leave the device.
- No screenshots. Reason: a screenshot of a writing app shows the writing.
- During the beta, TestFlight's own feedback also works; this intent is for the shipped app.
- The privacy policy and labels (intent 040) must list the feedback data.
- Tier: core.
- Depends on: intent 002, intent 014, intent 084.
