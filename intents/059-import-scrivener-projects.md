---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Import Scrivener projects

## Goal
Read Scrivener 3 `.scriv` packages, the most valuable structured format among serious novelists.

## Scope
**In scope:**

- The `.scrivx` binder, with the Draft hierarchy becoming parts and chapters. Scrivener documents below chapter level become titled scene breaks.
- `content.rtf`, `synopsis.txt` and `notes.rtf`.
- Labels, status and keywords become tags.
- Research becomes notes and assets.
- Characters and Places folders become entries (confirmed in the preview).
- Package access on iOS.

**Out of scope:**

Scrivener 2 and Windows 1 formats (detect them and ask the author to export `.docx`); compile settings; snapshots.

## Acceptance criteria
- [ ] The Novel template sample imports with binder order intact.
- [ ] Synopses and notes attach to the right nodes.
- [ ] RTF italics survive.
- [ ] A package picked in the iOS Files app imports.

## Notes
- Scrivener's internal format is unverified. Use scrivsidian (MIT) as a reference.
- Tier: later.
- Depends on: intent 010.
- Research (reports in `docs/research/`): interop L1, D3.
