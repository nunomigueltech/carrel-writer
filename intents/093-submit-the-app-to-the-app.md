---
status: pending
updated: 2026-12-03
owner: ""
area: release
---

# Submit the app to the App Store

## Goal
Get Carrel through App Store review and on sale as one universal purchase for Mac and iPhone. Intent 002 builds the TestFlight pipeline and leaves submission out; this covers everything the store needs.

## Scope
**In scope:**

- The listing: name, subtitle, description, keywords, category, and screenshots for Mac and iPhone (and iPad if intent 087 has shipped).
- The age rating questionnaire.
- Privacy labels (filed by intent 040) and privacy policy and support addresses (intent 092).
- Export compliance answers.
- App Review notes: how to try the app without an account, and a reviewer sign-in for sync and AI.
- A phased release on both platforms.
- The price, as the owner decides it.

**Out of scope:**

The pricing and subscription decision (the held subscriptions proposal); TestFlight builds (intent 002); a marketing website.

## Acceptance criteria
- [ ] The Mac and iPhone apps are approved and on sale as one universal purchase.
- [ ] The listing's screenshots come from the shipped build, with sample text, not anyone's real manuscript.
- [ ] The reviewer can sign in and see sync working, with the steps written in the review notes.
- [ ] The listing and screenshots show no AI feature. Reason: AI is hidden until switched on.

## Notes
- Sign-in uses Apple or an emailed code, which a reviewer cannot receive. Provide a review account that works without the email step, and check how Supabase supports that before submitting (unverified).
- App Review rules on sharing personal data with third-party AI need clear disclosure and consent; intent 042's consent sheet is the answer, and the review notes point to it.
- The price is the owner's decision. If it has not been made when everything else is ready, stop and ask.
- Tier: core.
- Depends on: intent 002, intent 040, intent 089, intent 092.
