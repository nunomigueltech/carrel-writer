---
status: pending
updated: 2026-12-03
owner: ""
area: interop
---

# Define the open project archive

## Goal
Define a documented, zipped `.carrel` archive that is readable and lossless. It is the "leave any time" guarantee, the unit of backup and restore, and the "Export everything" action.

## Scope
**In scope:**

- Archive contents:
  - `project.json` manifest;
  - `chapters/NN-title.md`, readable;
  - `chapters/<id>.json`, the exact ChapterDoc;
  - notes and entries as Markdown with YAML front matter, plus exact JSON;
  - `comments.json` with anchors;
  - `assets/`;
  - `history/<doc>`, the CRDT document bytes in the format intent 004 chooses, on by default;
  - `FORMAT.md`.
- A schema version.
- Restoring into a new work, through intent 010's committer.
- Settings ▸ "Export everything", covering all works plus the inbox.

**Out of scope:**

scheduled backups (intent 013); cloud storage.

## Acceptance criteria
- [ ] An automated test on a rich fixture shows export → import yields an equal work: structure, text, marks, origin, notes, entries, comments, assets and metadata.
- [ ] Unzipped chapters read in order in any Markdown editor.
- [ ] `FORMAT.md` describes every file and field.
- [ ] Restoring with `history/` restores version history.
- [ ] "Export everything" includes every work and every inbox item.

## Notes
- Settles interop Q5: chapters are stored both as Markdown and as JSON, and the JSON wins on restore. Reason: readable and exact.
- Tier: foundation.
- Depends on: intent 010, intent 011.
- Research (reports in `docs/research/`): interop F3, open Q5; data C4, D13; product D37, P38 (export everything); client D2(b).
