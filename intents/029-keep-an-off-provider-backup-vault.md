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

- A dedicated AWS account and bucket with versioning, Object Lock for 35 days, and a lifecycle rule to a cheaper class with expiry at about 1 year. The bucket runs in governance mode during setup and the restore drill, and its default switches to compliance mode once a restore drill has passed.
- A scheduled GitHub Action that is incremental:
  - document chunks and snapshots are copied once, as immutable content-addressed objects;
  - a nightly `pg_dump` of the metadata tables only, without `doc_changes`;
  - a Markdown rendering of every manuscript;
  - Storage files, copied incrementally.
- It sets the "captured" flag that intent 015 relies on.
- Alerts on failure.
- A restore script and a runbook in `backend/`.

**Out of scope:**

cross-region replication.

## Acceptance criteria
- [ ] The job runs nightly and alerts on failure.
- [ ] The job's credentials cannot delete backups.
- [ ] With the bucket in compliance mode, an admin credential cannot delete a locked version.
- [ ] A second nightly run copies only new objects, and the run's size and cost are recorded.
- [ ] A restore drill into a scratch project succeeds, and the runbook is in the repo.
- [ ] The Markdown copies are readable without the app.

## Notes
- Markdown rendering uses the TypeScript ChapterDoc serializer on Linux, checked against the same golden fixtures. automerge-swift and loro-swift do not build on Linux, so a CarrelKit CLI would need a macOS runner.
- Governance mode can be bypassed by any principal with `s3:BypassGovernanceRetention`, and the S3 console sends the bypass header by default. Only compliance mode stops every user, including root. So the promise "even we cannot delete it for 35 days" is true only in compliance mode. Compliance mode also keeps the GDPR delay at 35 days or less, which matches intent 040.
- S3 cost is $0.0245/GB-month in Frankfurt, and Glacier Instant Retrieval is $0.005. An incremental vault costs about $1.5 a month at 1,000 users and about $15 at 10,000. A naive nightly full `pg_dump`, locked for 35 days and kept for a year, would cost about $140 at 10,000 users.
- Default retention: 35 days locked, about 1 year in total.
- Tier: core.
- Depends on: intent 015, intent 016.
- Research (reports in `docs/research/`): data C3, D2, D5; data open Q6.
