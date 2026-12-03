---
status: pending
updated: 2026-12-03
owner: ""
area: release
---

# Ship an empty app to TestFlight

## Goal
Get the build-and-distribute pipe working end to end. Xcode Cloud builds an empty SwiftUI multiplatform app (macOS and iOS), and the first user installs it through TestFlight on their MacBook and iPhone.

## Scope
**In scope:**

- Apple Developer Program enrolment.
- Bundle ID and App Store Connect record.
- Xcode project linking CarrelKit.
- An Xcode Cloud workflow on `main` that uploads to TestFlight, with automatic build numbers.
- Minimum OS 26.
- `apple/README` documenting the process.

**Out of scope:**

the watch target (intent 068); App Store submission (intent 093); push entitlement (intent 052).

## Acceptance criteria
- [ ] The app installs from TestFlight on the first user's Mac and iPhone and shows a placeholder screen.
- [ ] Xcode Cloud builds both platforms from `main` with no manual steps.
- [ ] Build numbers increment automatically.
- [ ] The process is documented.

## Notes
- Default hardware is a base Apple-silicon Mac mini. Alternatives are a rented cloud Mac at about $109/month, or the first user's MacBook.
- Xcode Cloud includes 25 hours a month. It stays the path for signing and TestFlight.
- GitHub-hosted macOS runners are free while the repo is public (they cost $0.062 a minute if it goes private). Use them for the CRDT target and for `xcodebuild` compile checks before the Mac arrives (intent 001).
- Default distribution at launch is one App Store universal purchase. Pricing is held in the held subscriptions proposal.
- Tier: foundation.
- Depends on: intent 001.
- Research (reports in `docs/research/`): client F2, D9; client open Q1, Q3, Q6.
