---
status: pending
updated: 2026-12-03
owner: ""
area: release
---

# Publish the privacy, terms and AI policies

## Goal
Publish the privacy policy, the terms of use and the AI policy in plain language at fixed public addresses, after one legal review. Intent 040 drafts the privacy policy and intent 042 writes the AI policy page; nobody owns the terms, publishing them, or the single legal review that several intents rely on.

## Scope
**In scope:**

- Terms of use, in plain language.
- Publishing the three documents as static pages at fixed addresses, on the same static host that serves `changelog.json` (intent 039).
- Each document dated, with a short list of changes.
- Links from Settings, from the onboarding promise (intent 017), from the AI consent sheet (intent 042) and from App Store Connect (privacy policy and support addresses).
- A material change shown once in the app through What's New (intent 039).
- One legal review before public launch, covering: the three documents; the promise copy (intent 017); the AI consent and policy wording (intent 042); the authorship report wording (intent 065); and the AI marking form (intent 069).
- A support contact address.

**Out of scope:**

The privacy policy draft, privacy labels and data processing agreements (intent 040); the AI policy content and consent sheet (intent 042); App Store submission (intent 093).

## Acceptance criteria
- [ ] The three documents are reachable at fixed public addresses and from every place listed above.
- [ ] The legal review is done, and each reviewed text is updated or its open points are listed here.
- [ ] Each document shows its date and change list.
- [ ] Changing a document and releasing shows the change once in What's New.

## Notes
- Plain language first; legal terms only where the law needs them. Reason: the author should understand what she agrees to.
- Data region and processor names follow intent 040 and the architecture (EU, Frankfurt).
- Tier: core.
- Depends on: intent 039, intent 040, intent 042.
