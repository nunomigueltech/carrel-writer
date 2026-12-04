---
status: pending
updated: 2026-12-03
owner: ""
area: release
---

# Watch backend spend

## Goal
Watch the backend's limits and costs so that a quota or spend cap never stops the author's sync without warning. Intent 041 watches AI cost per author; nothing yet watches Supabase, S3 or email, or the Realtime spend cap that turns 500 connections into a hard limit (intent 015).

## Scope
**In scope:**

- Alerts to the developer, by email, when any of these passes 60% and 85% of its plan limit or budget:
  - Supabase: database size, Storage size, egress, Realtime concurrent connections and messages, Edge Function invocations, monthly active users;
  - AWS: the vault account (intent 029) and the email-sending service, through AWS Budgets;
  - total monthly AI spend across all authors (intent 041's `ai_usage`).
- A short runbook for each alert, including turning the Realtime spend cap off before about 500 concurrent users.
- An alert when sync calls or Edge Functions start failing at a high rate.
- A monthly cost summary.

**Out of scope:**

The per-author AI cost view and quotas (intent 041); vault job failure alerts (intent 029); anything the author sees.

## Acceptance criteria
- [ ] Each listed metric has an alert, and a test alert for each reaches the developer's inbox.
- [ ] The runbook covers every alert with the action to take.
- [ ] A simulated failure rate on the sync calls triggers its alert.
- [ ] The monthly summary arrives and matches the providers' bills within 10%.

## Notes
- Use each provider's own budget and usage alerts where they exist; a weekly scheduled GitHub Action covers the rest. Reason: no new vendor.
- Whether Supabase exposes every listed metric through an API is unverified. Check before building, and record any metric that can only be read from the dashboard.
- Tier: core.
- Depends on: intent 014, intent 015, intent 029, intent 041.
