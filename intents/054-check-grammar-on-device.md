---
status: pending
updated: 2026-12-03
owner: ""
area: editor
---

# Check grammar on device

## Goal
Offer offline English grammar checking tuned for fiction, using Harper (Apache-2.0). It is not AI, and no text leaves the device.

## Scope
**In scope:**

- Embedding Harper. A short spike first compares its WASM/JS build (`harper.js`, published on npm under Apache-2.0) inside the editor bundle with a Rust static library called from Swift. The spike measures the bundle size and the load time in WKWebView.
- Per-rule toggles.
- Fiction defaults that relax rules inside dialogue.
- The world and project dictionaries.
- Showing results through the intent 026 decoration path.

**Out of scope:**

other languages; LLM grammar.

## Acceptance criteria
- [ ] A 5,000-word chapter checks in under 200 ms on an M1.
- [ ] Rules can be suppressed inside quoted dialogue.
- [ ] It works offline with AI off.
- [ ] The licence is in the acknowledgements.

## Notes
- The WASM route is preferred because the editor is web-based. A WASM build exists. The npm package unpacks to 95.8 MB across several builds, and the size of the WASM actually shipped is unverified.
- Default: English-only.
- Tier: later.
- Depends on: intent 026.
- Research (reports in `docs/research/`): ai AI-15, D11; interop D9.5.
