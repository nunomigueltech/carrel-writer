---
status: pending
updated: 2026-12-03
owner: ""
area: foundation
---

# Scaffold the monorepo with Linux CI

## Goal
Create the repo layout so that the Swift package and the TypeScript editor build and test in CI: on Linux for everything except the targets that link the CRDT library, which are tested on a GitHub-hosted macOS runner. This gives agents a working base before Apple tooling is available, and puts the review checklists in place from the first PR.

## Scope
**In scope:**

- `apple/CarrelKit` SwiftPM package with empty `CarrelModel`, `CarrelStore`, `CarrelSync` and `CarrelCRDT` targets. Only `CarrelCRDT` (or a store adapter that depends on it) may link the CRDT library. `CarrelModel` and the GRDB parts of `CarrelStore` stay free of it.
- `editor/` (pnpm, Vite, Vitest), `schema/`, and an empty `backend/`.
- A GitHub Actions Linux workflow, required on every PR.
- A GitHub Actions job on a GitHub-hosted macOS runner that tests the `CarrelCRDT` target and any target that links the CRDT library, also required on every PR.
- A README covering the layout and local commands.
- A PR template with the accessibility checklist (Dynamic Type, VoiceOver, keyboard path, no meaning by colour alone, Reduce Motion) and an "AI stays hidden" check.
- A dependency licence policy.

**Out of scope:**

the Xcode project (intent 002); Apple-only targets; the WebKit Playwright run (intent 005); Supabase (intent 014).

## Acceptance criteria
- [ ] `swift test` passes on Linux for every CarrelKit target that does not link the CRDT library.
- [ ] `swift test` passes on the macOS runner for `CarrelCRDT`.
- [ ] `pnpm test` passes in `editor/`.
- [ ] CI runs the Linux and macOS jobs on every PR, and branch protection requires them to pass.
- [ ] The README documents the layout and commands.
- [ ] The PR template contains the accessibility and AI-hidden checks.
- [ ] The licence policy is written down, and CI or a script flags GPL and AGPL dependencies.

## Notes
- Default licence posture is proprietary-compatible: no GPL or AGPL dependencies. Reason: keeps every licensing option open.
- The repo is public, so no personal details go in code, fixtures or docs.
- Standard GitHub-hosted runners, macOS included, are free for public repositories. If the repo goes private, macOS costs $0.062 a minute.
- automerge-swift refuses to compile on Linux on purpose (`#error` in `_AutomergeLinux.swift`; upstream issue 201 is open), and loro-swift is Apple-only too. So the CRDT library cannot be in the Linux build. If intent 004 picks a candidate that does build on Linux, the macOS job can shrink.
- Tier: foundation.
- Depends on: none.
- Research (reports in `docs/research/`): client F1, D6; product P27, D34 (accessibility checklist); client open Q7 (licence).
