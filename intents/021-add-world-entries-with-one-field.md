---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Add world entries with one field

## Goal
Make a world entry as light as "name, maybe a line, some tags", exactly as the owner asked. Everything else stays behind "More". Entries live in the World document.

## Scope
**In scope:**

- A World list grouped by kind tag, with search.
- A New Entry popover: Name, line and tags.
- An entry page with progressive sections: body (notes-mode editor), "Also called…" aliases, and an image (via intent 016).
- Five suggested kind tags (person, place, thing, group, lore) with icons, plus the author's own tags.
- A "Don't highlight" switch.
- Delete with undo.

**Out of scope:**

the facts table; relationships; per-entry history (intent 085).

## Acceptance criteria
- [ ] Creating an entry needs only a name and Return.
- [ ] An entry with only a name shows no empty fields.
- [ ] Aliases can be added from "Also called…".
- [ ] Entries can be filtered by tag.
- [ ] Delete can be undone.

## Notes
- No typed fields or templates. Reason: the owner's "1 field, maybe 2 and some tags".
- Tier: core.
- Depends on: intent 007, intent 009.
- Research (reports in `docs/research/`): product P08, D6, D7, D10; client C3 (entities, light).
