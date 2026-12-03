---
status: pending
updated: 2026-12-03
owner: ""
area: data
---

# Stand up Supabase and sign-in

## Goal
Set up dev and prod Supabase projects with the schema kept as migrations in the repo. Add Sign in with Apple and email one-time codes. The app stays fully usable signed out, and only asks the author to sign in when they turn on sync, sharing or AI.

## Scope
**In scope:**

- `backend/supabase` with CLI migrations, applied to dev from CI.
- `supabase db reset` reproduces prod.
- Region EU (Frankfurt), chosen as the specific `eu-central-1` region, not the general "Europe" region, which may place the project anywhere in the EU.
- The service key exists only in function secrets.
- A `profiles` table with RLS.
- Native Sign in with Apple through `signInWithIdToken`, storing the name on first sign-in.
- Email one-time code and session refresh.
- A custom SMTP provider (Amazon SES in our AWS account, or Resend or Postmark) and the one-time-code email template with the `{{ .Token }}` code. Supabase's built-in mailer only sends to team members, at about 2 emails an hour.
- A non-blocking "Keep this safe on all your devices" prompt after the first session.

**Out of scope:**

passkeys; Google sign-in; account deletion (intent 040); uploading local work (intent 015).

## Acceptance criteria
- [ ] Both methods produce a session on macOS and iOS.
- [ ] An email code reaches an address that is not a project team member.
- [ ] The Apple name is persisted on first sign-in.
- [ ] The app is fully usable offline and signed out.
- [ ] An RLS test denies access to another user's profile.
- [ ] Migrations run in CI.

## Notes
- Prod moves to Pro ($25/month) when sync goes live for the first user. The Free tier, which pauses after a week, is for dev only.
- CloudKit was rejected: no server-side access, and sharing is limited to Apple IDs.
- Pin supabase-swift 2.x (2.55.8 on 2026-11-24). A 3.0 alpha rebuilds Realtime and needs Swift 6.2, so expect a migration in 2027.
- Defaults: no E2EE in v1; budget about $25/month.
- Tier: foundation.
- Depends on: intent 001, intent 009.
- Research (reports in `docs/research/`): data F2, F3, D1, D6, D7, open Q1–Q3, Q5; product D33.
