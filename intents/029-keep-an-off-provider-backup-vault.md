---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Keep an off-provider backup vault on S3

## Goal
Take a nightly, immutable backup of all server data into a separate AWS account, and keep a tested restore runbook. This is the owner's S3, used for the job S3 is right for.

## Scope
**In scope:**

- A dedicated AWS account and bucket with versioning, Object Lock in governance mode for 35 days, and a lifecycle rule to a cheaper class with expiry at about 1 year.
- A scheduled GitHub Action that captures:
  - a `pg_dump`;
  - all documents;
  - a Markdown rendering of every manuscript;
  - incremental Storage files.
- It sets the "captured" flag that intent 015 relies on.
- Alerts on failure.
- A restore script and a runbook in `backend/`.

**Out of scope:**

cross-region replication.

## Acceptance criteria
- [ ] The job runs nightly and alerts on failure.
- [ ] The job's credentials cannot delete backups.
- [ ] A restore drill into a scratch project succeeds, and the runbook is in the repo.
- [ ] The Markdown copies are readable without the app.

## Notes
- Markdown rendering uses a CarrelKit CLI on Linux if automerge-swift builds there (intent 004). Otherwise it uses the TypeScript ChapterDoc serializer, checked against the same golden fixtures.
- S3 cost is about $0.023/GB-month [unverified].
- Default retention: 35 days locked, about 1 year in total.
- Tier: core.
- Depends on: intent 015, intent 016.
- Research (reports in `docs/research/`): data C3, D2, D5; data open Q6.
