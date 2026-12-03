---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Gate AI behind one opt-in switch

## Goal
Make AI provably invisible and inert until the author opts in, and make the opt-in informed and checkable afterwards. Every AI surface and network path goes through one gate.

## Scope
**In scope:**

- **The master switch**
  - A single Settings row, "Writing assistant (AI)…", which is the only AI string a user who has not opted in can see.
  - A consent sheet, shown before the switch turns on.
  - Turning AI on asks the author to sign in if they are signed out.
- **Finer controls**
  - Per-feature switches with a "recommended set" button.
  - A per-project "Human-only" lock.
  - A per-item "Keep this out of AI" flag.
- **Turning it off and checking what happened**
  - Turning AI off hides AI notes without deleting them. A "Delete all assistant notes" action is available.
  - The plain-language AI policy page.
  - An on-device activity log (time, feature, included items, approximate cost) with view and clear.
  - "What did the assistant see?" links from every AI surface.
- Apple Writing Tools stays off. An advanced "Allow Writing Tools" toggle appears only with AI on.

**Out of scope:**

individual features; collaborator rules (intent 067).

## Acceptance criteria
- [ ] On a fresh install, a UI test walks every screen and menu and finds no AI string except the single Settings row.
- [ ] With AI off, a scripted editing session makes zero requests to `/ai/*`.
- [ ] Turning AI off and on again restores AI notes unchanged.
- [ ] A Human-only project shows no AI controls.
- [ ] A flagged item never appears in an assembled request.
- [ ] The switch cannot turn on without the consent sheet.
- [ ] Each request creates one log entry naming the included chapters and entries.

## Notes
- Spelling, dictation and voice notes are not AI and are never gated.
- Defaults: the Settings row is acceptable as the only trace of AI; policy wording gets a legal review before public launch.
- Tier: core.
- Depends on: intent 041, intent 009.
- Research (reports in `docs/research/`): ai AI-01, AI-04, D4, D5, D17, Appendix B; ai open Q5, Q6, Q8.
