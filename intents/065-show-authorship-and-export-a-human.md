---
status: pending
updated: 2026-12-03
owner: ""
area: ai
---

# Show authorship and export a human-authored record

## Goal
Use the intent 008 origin record. An authorship view colours text by origin, and a per-project report (PDF plus JSON) helps the author answer KDP, Authors Guild and Copyright Office questions honestly. It serves the brief's "original human work".

## Scope
**In scope:**

- The authorship view toggle.
- The report:
  - the share of characters by origin, per chapter;
  - whether the project was locked Human-only;
  - which AI features were used and how often;
  - where any AI-origin text is in the manuscript;
  - the KDP and Authors Guild mapping text;
  - a content hash;
  - a "not a certification" statement.

**Out of scope:**

signing; C2PA; keystroke replay.

## Acceptance criteria
- [ ] One AI-origin sentence in Ch 4 shows under Ch 4, and the KDP mapping says "AI-generated, disclose".
- [ ] A Human-only project reports 0 AI characters.
- [ ] The JSON validates against a published schema.
- [ ] The hash changes when any manuscript character changes.

## Notes
- The wording gets a legal review before public launch.
- Dictation through the system keyboard counts as typed (see intent 008).
- Tier: later.
- Depends on: intent 008, intent 042.
- Research (reports in `docs/research/`): ai AI-12, AI-02 (authorship view), D13; ai open Q6.
