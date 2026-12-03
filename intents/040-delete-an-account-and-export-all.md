---
status: pending
updated: 2026-12-03
owner: ""
area: platform
---

# Delete an account and export all its data

## Goal
Meet GDPR and App Store obligations: download everything, and delete the account in the app. Prepare the privacy policy and the App Store privacy labels.

## Scope
**In scope:**

- Data export: intent 012's "Export everything" plus audio, as a ZIP.
- In-app deletion:
  - remove database rows and Storage files;
  - revoke the Sign in with Apple token;
  - email confirmation;
  - purge from the vault when retention ends.
- A privacy policy draft with the plain-language promises.
- Privacy labels: email, user content and user ID, all linked to the user and none used for tracking.
- DPAs with Supabase, AWS and the AI provider.

**Out of scope:**

legal review (non-blocking owner question).

## Acceptance criteria
- [ ] The export contains every work, note, entry, inbox item and audio file.
- [ ] A deleted account cannot sign in and has no rows left.
- [ ] Local data stays on the device unless the author also deletes it.
- [ ] The privacy labels are filed in App Store Connect.

## Notes
- The exact wording of guideline 5.1.1(v) is unverified.
- Tier: core.
- Depends on: intent 012, intent 014, intent 015, intent 016, intent 029.
- Research (reports in `docs/research/`): data C5, D7.
