---
status: pending
updated: 2026-12-03
owner: ""
area: foundation
---

# Scaffold the monorepo with Linux CI

## Goal
Create the repo layout so that the Swift package and the TypeScript editor build and test on Linux in CI. This gives agents a working base before Apple tooling is available, and puts the review checklists in place from the first PR.

## Scope
**In scope:**

- `apple/CarrelKit` SwiftPM package with empty `CarrelModel`, `CarrelStore` and `CarrelSync` targets.
- `editor/` (pnpm, Vite, Vitest), `schema/`, and an empty `backend/`.
- A GitHub Actions Linux workflow, required on every PR.
- A README covering the layout and local commands.
- A PR template with the accessibility checklist (Dynamic Type, VoiceOver, keyboard path, no meaning by colour alone, Reduce Motion) and an "AI stays hidden" check.
- A dependency licence policy.

**Out of scope:**

the Xcode project (intent 002); Apple-only targets; the WebKit Playwright run (intent 005); Supabase (intent 014).

## Acceptance criteria
- [ ] `swift test` passes on Linux for CarrelKit.
- [ ] `pnpm test` passes in `editor/`.
- [ ] CI runs both on every PR, and branch protection requires CI to pass.
- [ ] The README documents the layout and commands.
- [ ] The PR template contains the accessibility and AI-hidden checks.
- [ ] The licence policy is written down, and CI or a script flags GPL and AGPL dependencies.

## Notes
- Default licence posture is proprietary-compatible: no GPL or AGPL dependencies. Reason: keeps every licensing option open.
- The repo is public, so no personal details go in code, fixtures or docs.
- Tier: foundation.
- Depends on: none.
- Research (reports in `docs/research/`): client F1, D6; product P27, D34 (accessibility checklist); client open Q7 (licence).
