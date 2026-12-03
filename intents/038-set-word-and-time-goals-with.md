---
status: pending
updated: 2026-12-03
owner: ""
area: goals
---

# Set word and time goals with gentle feedback

## Goal
Count typed words honestly and support an optional daily word target, an optional daily time target and an optional project deadline. Show progress through a quiet ring, a weekly rhythm, rest days and grace, with no guilt.

## Scope
**In scope:**

- Typed words come from intent 008's delta: paste and import are excluded, and deletions never subtract from today. Net words are shown in stats only.
- Active-minutes tracking with an optional time target.
- A writing day counts if the word target is met, OR 20 or more active minutes are logged, OR a chapter is marked Revising or Done.
- A deadline goal that re-spreads silently across planned writing days.
- Rhythm: writing days this week against a target (default 5), and a run of weeks.
- Rest days, pausing until a date, and earned grace (up to 2 days).
- A ring in the Mac toolbar and the iPhone editor, with a popover showing today and the week.
- On meeting the goal: a soft haptic and a short line of text. A chime is available, off by default.
- Milestone cards.

**Out of scope:**

sprints and stats (intent 057); widgets (intent 058); reminders (intent 039).

## Acceptance criteria
- [ ] Pasting 500 words adds 0 to today, and deleting 200 does not reduce it.
- [ ] Falling behind changes today's target, and no "behind by" text appears anywhere.
- [ ] Twenty active minutes with no new words counts as a writing day.
- [ ] Pausing for a week leaves the run unchanged, and banked grace covers a missed day.
- [ ] No screen ever states that a streak or run was lost.
- [ ] Reduce Motion gets a static message.
- [ ] Time-zone and day-boundary tests pass.

## Notes
- Default is a weekly rhythm, not a daily streak. Ask the first user (non-blocking question). A daily rhythm of 7 with grace uses the same engine.
- The case for flexible goals rests on streak research (broken-streak awareness lowers later engagement; Duolingo found up to 2 streak freezes raised daily active learners), not on NaNoWriMo's successors. The largest successor, Novel November, kept the 50,000-words-in-30-days format. Consider a one-tap "50k in November" deadline template.
- Tier: core.
- Depends on: intent 009, intent 008.
- Research (reports in `docs/research/`): product P19, P20, D22–D26; client C5.
