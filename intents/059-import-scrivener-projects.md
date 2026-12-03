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
- [ ] A package picked in the iOS Files app imports, including one that keeps its files under `Mobile/Data`.

## Notes
- Literature & Latte does not formally document the format. The Scrivener 3 layout (`.scrivx` plus `Files/Data/<UUID>/content.rtf`, `notes.rtf`, `synopsis.txt`) is confirmed from open-source parsers.
- A project created on iOS and never opened on a desktop keeps the same folders under `Mobile/Data`. Import must handle that layout, which the "picked in the iOS Files app" criterion invites.
- Detect the old layout (`Files/Docs/<n>.rtf`, formats 1.0 and 1.5) and ask for a `.docx` export.
- Use scrivsidian (MIT) as the only code reference. skribisto's importer (GPL-3.0) and scrivener-mcp (AGPL-3.0) may be used for format facts only, never copied (intent 001's licence policy).
- Tier: later.
- Depends on: intent 010.
- Research (reports in `docs/research/`): interop L1, D3.
