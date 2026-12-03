---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Let the assistant cowork in notes

## Goal
This is the owner's favourite feature. As the author jots in notes documents, the assistant adds clearly distinct, sourced note blocks, so the notes build up over time. It never writes in chapter prose.

## Scope
**In scope:**

- The `assistant_note` block, with its type, sources, request id, model and time, and its distinct style.
- Triggers:
  - a pause of about 20 s plus at least 40 new words;
  - ⌘J or "Think with me";
  - a click in the margin.
- Responses take the form `{speak, notes[≤3]}`, with duplicates dropped.
- Limits:
  - at most 1 automatic contribution per 2 minutes;
  - at most 30 per document per day;
  - automatic triggers pause after 3 dismissals in a row;
  - nothing triggers while the author types fast.
- Note actions:
  - keep;
  - dismiss, with an optional reason;
  - reply;
  - move to an entry or to chapter notes.
- A chatty / gentle / off setting.
- Coworking runs in chapter notes, entry bodies and inbox items.

**Out of scope:**

coworking in chapter prose; multi-user coworking.

## Acceptance criteria
- [ ] In a scripted 30-minute session, there are 15 or fewer automatic contributions and none within 2 minutes of the previous one.
- [ ] `speak: false` inserts nothing.
- [ ] After 3 dismissals, automatic triggers stop while ⌘J still works.
- [ ] Editing an AI note marks only the typed characters as typed.
- [ ] Each assistant note carries machine-readable AI marking.
- [ ] The scripted session costs under $0.02.

## Notes
no extra decisions beyond `docs/architecture.md`.
- AI output needs machine-readable marking from launch (EU AI Act Article 50(2) applies to new systems since 2 Aug 2026). The `ai` origin record is the source, and the legal review (intent 042) settles the form.
- Tier: core.
- Depends on: intent 044, intent 018, intent 008.
- Research (reports in `docs/research/`): ai AI-08, D9, §2.1.
