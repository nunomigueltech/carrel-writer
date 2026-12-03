---
status: pending
updated: 2026-12-03
owner: ""
area: world
---

# Autocomplete names and link them in notes

## Goal
Offer known names as quiet completions in the prose, and give notes and entry bodies explicit links to entries. Both use the same name picker.

## Scope
**In scope:**

- Ghost-text completion after 3 typed characters that prefix-match a name or alias and are not already a complete dictionary word.
- Tab accepts on Mac; on iPhone, tapping the accessory-bar suggestion accepts.
- Space and Return never accept.
- The prefix is suppressed after it is ignored twice in a session.
- A Settings toggle.
- In notes: `[[` or `@` opens the picker and inserts an `entity_link` chip.
- Unlinked mentions in notes are also detected.

**Out of scope:**

labelled relationships; a graph view; AI completion.

## Acceptance criteria
- [ ] Typing "Mar" with an entry "Maravel" shows "avel" as ghost text.
- [ ] Space and Return never accept.
- [ ] Typing `[[Ma` in a note offers the entry, and choosing it inserts a chip that opens the entry.
- [ ] The feature can be turned off.
- [ ] It coexists with the iOS predictive bar, following intent 006's findings.

## Notes
- Ghost text after 3 characters (product), not a popup after 2 (client). Reason: lighter, and fewer accidental names.
- Tier: core.
- Depends on: intent 022, intent 018.
- Research (reports in `docs/research/`): product P12 (links), P13, D8, D16; client C4.
