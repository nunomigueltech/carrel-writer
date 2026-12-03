> Research input, written 2026-12-03 by one of five independent researchers. Where it disagrees with `docs/architecture.md` or with an intent, those win. Its own proposed-intent IDs are cited from intents as `data <ID>`.

# Carrel Writer: data, sync, backup and collaboration backend

Researched 2026-12-03. **[V]** means verified against the source shown, fetched on 2026-12-03. **[A]** means assumed or from memory, still to be checked.

Limitation: the shared web-search budget ran out before four facts could be checked, so they are marked [A]:

- Supabase passkey support
- Supabase Realtime quotas
- the exact wording of App Store guideline 5.1.1(v)
- Apple's on-device speech APIs on watchOS

None of these changes a decision.

---

## TL;DR

- **Backend:** Supabase (Postgres, Auth, Storage, Edge Functions, Realtime), on the Pro plan, in one region.
- **Independent backup:** a separate AWS S3 bucket with versioning and Object Lock. This is the right job for S3.
- **Manuscript sync:** local-first with **Automerge CRDT documents**. There is one document per chapter plus one project document.
  - Each device stores the documents in local SQLite.
  - The server stores the documents as opaque change chunks and relays them.
  - This one mechanism covers multi-device sync, version history and, later, collaboration.
- **No CloudKit and no "S3 alone".** No end-to-end encryption in v1.
- **Real-time co-editing is deferred.** The data model is ready for it from day one.

---

## 1. Decisions

### D1. The primary backend is Supabase Pro, with one project in one region.

**Reasoning**
- One developer needs managed auth, a relational database for sharing and permissions, blob storage, serverless functions and realtime, all from one vendor with one bill.
- Supabase is Postgres underneath, so it is boring and portable. It is open source and can be self-hosted if we leave.
- Its Swift SDK is mature: v2.55.8 was released 2026-11-24, and it requires iOS 16+ and macOS 13+ [V, github.com/supabase/supabase-swift].
- It has JS and Kotlin clients for a future web or Android reader [A for the Kotlin client's current status].
- Pro costs $25/mo. That includes 8 GB of database, 100 GB of storage, 100K MAU and 250 GB of egress, plus a $10 compute credit that covers a Micro instance [V, supabase.com/pricing].

**Rejected alternatives**
- **Apple CloudKit (private DB plus CKShare).** It is free and Apple-native, but it fails three hard needs:
  1. We cannot read a user's private database from a server, so we could not run our own backups, server-side exports or a share-to-Android/web flow.
  2. CKShare participants need an Apple ID, so non-Apple collaborators and the Android reader are blocked. The CloudKit JS and web-services route exists [V, developer.apple.com/documentation/cloudkitjs], but it is Apple-ID-gated and a poor fit for Android.
  3. Private data counts against the user's iCloud quota [V, developer.apple.com/icloud/cloudkit].
  
  We need a server anyway for the AI proxy, so CloudKit would add a second system rather than replace one.
- **Firebase.**
  - Firestore is a document store, not relational, so sharing and role rules are awkward.
  - Cloud Storage needs the Blaze plan [V, firebase.google.com/pricing].
  - It brings Google lock-in, and nothing in it beats Supabase for this product.
- **AWS-native (S3 + DynamoDB/RDS + Cognito + Lambda).** It is cheap at small scale (Cognito Lite gives 10K free MAU; Lambda gives 1M free requests [V]), but it is five or more services to wire, secure and operate. That is too many moving parts for one developer.
- **Cloudflare (Workers + D1 + R2 + Durable Objects).** This is the strongest runner-up:
  - $5/mo [V].
  - R2 has zero egress [V].
  - D1 has 30-day Time Travel [V].
  - Durable Objects are the ideal shape for a per-document real-time room.
  
  It loses because it has no managed auth, so we would build Sign in with Apple, email and passkey flows ourselves or add a third vendor. It also has no managed Postgres with row-level security for sharing, and R2 lacks the S3 versioning and Object Lock APIs [V, developers.cloudflare.com/r2/api/s3/api]. We keep Cloudflare as the planned home for real-time co-editing if Supabase Realtime proves inadequate (see D9).
- **A small self-run server (Hetzner CPX02 at €5.49/mo [V], or Fly.io).** This is the cheapest option, but patching, backups, TLS, uptime and on-call all fall on one person. That contradicts the "never lose work" promise more than any vendor does.
- **Sync-engine products.** None fits a Swift app that merges prose:
  - **PowerSync:** a good Swift SDK (1.17.0, which includes watchOS 9+ [V]), but it does row-level SQLite sync with no text merge, and Pro costs $49/mo.
  - **ElectricSQL:** acquired by Databricks in 2026 and repositioned as an agent platform [V].
  - **Zero:** TypeScript only, with no offline writes [V].
  - **Ditto:** proprietary and mesh-focused, with no text CRDT [V].
  - **Jazz:** its Swift package is still alpha (2.0.0-alpha) [V].
  - **Triplit:** acquired by Supabase and community-maintained, TypeScript only [V].
  - **Convex:** Swift client 0.9.0, online-first, no offline editing [V].
  - **Instant:** shutting down. Cloud signups are closed and cloud apps shut down 2027-08-31 [V].
  - Hosted Yjs services: y-sweet's company joined Modal and the product has an unclear future [V]. Tiptap Collab starts at $59/mo and has no Swift client.

**What would change my mind**
- If the product commits to Apple-only forever, with no Android or web reader, no non-Apple collaborators, and accepts no server-side backups, then CloudKit with CKSyncEngine at $0 becomes attractive.
- If real-time co-editing becomes the v1 core, I would lead with Cloudflare Durable Objects plus a third-party auth service.

### D2. On the owner's S3 question: S3 is the backup vault and blob shelf, not the backend.

**Reasoning**
- S3 is durable, cheap object storage. It is the right tool for three jobs:
  1. **An independent, immutable backup copy**, using versioning plus Object Lock retention so even a compromised account or a bug cannot delete it.
  2. **Large blobs** such as audio, images and export bundles. Supabase Storage already serves these and is S3-compatible.
  3. **Export archives.**
- S3 is the wrong tool for everything else:
  - auth
  - permissions per shared work
  - querying a library
  - merging two devices' edits
  - realtime
  - push
  - quotas
- So something must sit on top of S3 for those jobs. That is Supabase.

**Concrete plan**
- Use a dedicated AWS account with one S3 bucket.
- Turn on versioning and Object Lock in governance mode with 35-day retention.
- Add a lifecycle rule that moves backups older than 35 days to a cheaper class and expires them at about a year.
- A nightly job pushes a full logical backup into it:
  - a Postgres dump
  - all CRDT documents
  - a rendered Markdown copy of every manuscript
  - all Storage blobs, incrementally
- Every stored version is billed at normal S3 rates [V, aws.amazon.com/s3/faqs]. At about $0.023/GB-month [A, third-party figure], that is cents at our scale.
- Putting it with a different provider from the primary also protects against a Supabase account or billing incident.

**Rejected alternatives**
- **R2 as the vault:** no versioning or Object Lock API, only "bucket locks" [V].
- **Backblaze B2** at $6.95/TB [V] is a fine alternative; its Object Lock is unverified [A].
- **Cross-region replication:** not needed at first. The second-provider copy is the stronger form of redundancy.

**What would change my mind:** if the owner prefers one bill and accepts one provider, we could replace the AWS vault with Supabase Storage plus PITR. I would not recommend that.

### D3. Sync model: Automerge CRDT documents everywhere user-authored. Decide the model now; defer the real-time transport.

**Reasoning**
- Offline writing on two devices, such as an iPhone on a plane while the Mac also gets edits, makes concurrent edits a certainty for the first user.
- Last-write-wins loses words. Conflict copies are exactly the "where did my chapter go?" fear we are trying to remove.
- A CRDT merges automatically, keeps full history (which gives us version history and point-in-time restore for free), and is the same mechanism a future co-editor needs. Choosing it now is what avoids painting us into a corner.

**Why Automerge**
- Automerge has the most production-ready Swift story for rich-ish prose:
  - automerge-swift 0.7.2 (2025-12-20) is a Rust core shipped via SwiftPM with a marks API [V, github.com/automerge/automerge-swift].
  - Its rich text model is Peritext, with marks and block markers [V, automerge.org/blog/rich-text].
  - Automerge 3 cut memory more than 10x; their Moby Dick example went from 700 MB to 1.3 MB [V, automerge.org/blog/automerge-3].
  - It has a first-class JS/WASM build for a future web reader or server-side rendering, plus a ProseMirror binding [V].
- **Loro** is the runner-up. loro-swift 1.19.1 was released 2026-11-24 and has the best time travel, but it calls itself "experimental" and its Swift README shows no marks API [V].
- **Yjs** is out for Swift: YSwift has been stale since 2024 and is marked WIP [V].

**Shape**
- A **project document** holds:
  - chapter order and titles
  - chapter notes
  - world entities (characters, places, tags)
  - goals settings
  - the trash
- There is one **document per chapter** for the text, so documents stay small and sharing can be per chapter or per work.
- There is one **inbox document** per user.
- The server stores append-only change chunks per document plus periodic compacted snapshots. It never needs to merge; clients merge.

**Must be decided up front**
1. The canonical format is Automerge documents, not plain files and not rows.
2. Every entity has a stable UUID.
3. Document boundaries are one project document plus one document per chapter.
4. The server is a dumb, append-only store and relay, and access control is per document.
5. Rich-text marks vocabulary: we use a small set (emphasis, strong, heading, scene break, comment anchor) and agree it with the editor researcher.

**Can be deferred**
- the real-time transport (websocket rooms)
- presence
- server-side merge or rendering
- suggestion mode
- switching the CRDT library behind the storage protocol

**Risks and mitigations**
- automerge-swift releases slowly, and automerge-repo-swift is dormant (0.3.2, 2024) [V].
  - So **we do not use automerge-repo**. We write our own small sync loop: push local changes, pull since a cursor. That is about a few hundred lines on each side.
  - We put a `ManuscriptStore` protocol around the library.
- automerge-swift does not declare watchOS [V]. The watch needs no CRDT; it only records audio.
- **Spike first (intent F1)** to prove TextKit/editor binding, 150K-word performance and the marks round trip.

**Rejected alternatives**
- Per-document last-write-wins with conflict copies: unsafe for this user.
- A custom operation log: reinventing a CRDT, badly.
- Sync engines: see D1.

**What would change my mind:** if the editor researcher picks an engine that cannot map edits to CRDT operations cheaply, fall back to **paragraph-level last-write-wins plus three-way text merge plus conflict copies only on a true same-paragraph clash**, still with UUIDs and history. If the F1 spike fails on Automerge, try Loro next.

### D4. Local storage: SQLite on device is the cache and index; Automerge bytes are the truth.

**Reasoning**
- Automerge document bytes are stored on device, for example via GRDB [A, the client researcher decides].
- SQLite derives queryable indexes from them, such as entity names for highlighting, word counts and goals.
- Every keystroke is persisted locally within about 1 second (debounced save of incremental changes). The network is never on the save path.

**Rejected alternative:** SwiftData or Core Data as the source of truth. That gives weaker control over the format and export.

**What would change my mind:** the client researcher's persistence choice, provided it can store opaque blobs plus indexes.

### D5. Safety is layered: local auto-save, full CRDT history, named drafts, a 30-day trash, a server copy, an immutable second-provider vault, and user-owned plain-text backups.

**Reasoning**
- Each layer covers a different failure:
  - a crash
  - a bad edit
  - a deleted chapter
  - a lost device
  - a dead or hacked server
  - our company disappearing
- The last layer, user-owned Markdown files, is what actually removes the fear.
- See section 3 for the guarantees in plain language.

**Rejected alternative:** relying on Supabase backups alone. Pro keeps 7 days of daily backups and **does not back up Storage objects** [V, supabase.com/docs/guides/platform/backups].

### D6. Auth: Sign in with Apple as primary, email one-time code as fallback, passkeys later. All via Supabase Auth.

**Reasoning**
- Native Sign in with Apple via `signInWithIdToken` needs no OAuth setup [V, supabase.com/docs/guides/auth/social-login/auth-apple].
- Email OTP covers the Android reader, a web reader and non-Apple collaborators.
- If we only offer our own email login plus Apple, guideline 4.8 is satisfied [V, forum quotes of guideline 4.8]. Adding Google login later is also fine, because Sign in with Apple is present.
- The app must store the Apple-provided name on first sign-in, because Apple supplies it only once [V].
- Passkeys: Supabase support is unverified [A]. Defer them to later.

**Rejected alternatives**
- **Passwords:** more support burden.
- **Clerk or Auth0:** a third vendor.

### D7. Security posture: standard server-side encryption, strict access control, no AI training, and no end-to-end encryption in v1.

**Reasoning**
- Traffic uses TLS everywhere.
- Data at rest is encrypted by Supabase, which runs on AWS, and by S3 [A, provider defaults].
- Postgres row-level security (RLS) is the permission model. The service-role key exists only in Edge Functions.

**Why not end-to-end encryption**
- E2EE conflicts with:
  - server-side AI features
  - sharing (you need key exchange per collaborator)
  - server-rendered backups and exports
  - search
  - **account recovery**: a writer who loses the key loses the novel, which violates the core promise
- Promise E2EE only if it becomes a market demand. Then it would be an opt-in "locked project" that has AI, sharing and recovery off.

**Promises in plain language**
- "Your writing is encrypted in transit and at rest."
- "Only you, and people you share with, can open it."
- "We never use your writing to train AI, and we never sell it."
- "AI features are off unless you turn them on. When on, only the text you send to an AI action leaves your device, to providers contractually barred from training on it."
- "Staff never read your writing unless you ask us to for support."

**Obligations**
- **GDPR:**
  - in-app export of all data
  - in-app account deletion
  - a data processing agreement (DPA) with Supabase, AWS and the LLM providers
  - a privacy policy and a record of processing
- **App Store:**
  - in-app account deletion with Sign in with Apple token revocation, under guideline 5.1.1(v) [A, from memory]
  - privacy labels: Contact Info (email), User Content (writing, audio), Identifiers (user ID), all "linked to you", none used for tracking
- **AI providers:** choose zero-retention or no-training tiers. Model choice is another researcher's job.

**What would change my mind:** a large user segment demanding E2EE, such as ghostwriters under NDA.

### D8. Sharing model: a per-document access list in Postgres. Phase it as async snapshot sharing, then async co-editing, then real-time.

**Reasoning**
- Because every manuscript is a set of documents, sharing means granting access on a work's documents. The roles are:
  - `reader`: pull only
  - `commenter`: pull, plus push to the work's comments document only
  - `editor`: push to text documents
- RLS enforces this at document granularity, which is all we need because the server never inspects document contents.
- Shared works appear in the recipient's library through a `work_members` table.
- Invitations are a token link or an email, accepted after sign-in.

**Rejected alternative:** CKShare, for the Apple-ID-only reason in D1.

**What would change my mind:** a need for per-paragraph permissions. Unlikely.

### D9. Real-time co-editing comes later and uses the same documents. Try Supabase Realtime Broadcast first, with a Cloudflare Durable Object room as the fallback.

**Reasoning**
- Live editing is just a lower-latency relay of the same Automerge sync messages, plus presence (cursor and who's here).
- Supabase Realtime has broadcast and presence channels. Its quotas and latency are unverified [A], so a spike decides.
- If it proves inadequate, a Durable Object per document is the canonical fit. Its costs: requests at $0.15/M after the first 1M, plus the Workers base of $5 [V, Cloudflare pricing].
- Persistence stays in Supabase in both cases.

### D10. Notifications: local notifications for goals and reminders; APNs from an Edge Function for collaborator activity; a static changelog for platform news.

**Reasoning**
- Goal reminders, streaks and "time to write" are all computed on device, so they need no server. They use `UNUserNotificationCenter` local notifications.
- Collaborator events (comment added, invited, chapter edited) follow this path:
  1. A Postgres trigger writes a row to a `notifications` table.
  2. A queue or webhook runs an Edge Function.
  3. The function sends to APNs using token auth (.p8) over HTTP/2.
- APNs requires HTTP/2 [V, Apple docs]. Deno's fetch handles HTTP/2 [A]. On Workers, a community APNs client exists [V, npm @fivesheepco/cloudflare-apns2].
- Notifications are batched as a digest to avoid spam.
- Platform updates go in a versioned `changelog.json` served from Storage or a CDN and shown in an in-app "What's new". They are never pushed unless the user opts in.

### D11. Ideas inbox and voice: audio is transcribed on device, the transcript lives in the inbox document, and audio is kept in private Storage until the user deletes it.

**Reasoning**
- The inbox is a per-user Automerge document of items (text, tags, an optional audio reference, an optional transcript), so it gets the same sync and backup.
- Audio is AAC mono at about 32 kbps, which is about 240 KB per minute [A, arithmetic].
- Audio goes to a private Supabase Storage bucket at `user_id/audio/uuid.m4a` and is included in the vault backup.
- Transcription is on device by default, using Apple's speech APIs [A: which API, and whether it runs on watchOS, is for the client researcher]. That is private and free. Server or LLM transcription is only an AI opt-in.
- The watch records and hands the file to the iPhone, or uploads it directly when on Wi-Fi.
- Retention defaults to keeping audio until the item is deleted. Deleted items go to the 30-day trash.
- "Dropbox" in the brief means this inbox. Dropbox the product is covered only as a backup destination (D5, folder-based).

### D12. AI gateway: a Supabase Edge Function `ai-proxy` with a per-user quota in Postgres.

**Reasoning**
- The function:
  1. checks the user's JWT
  2. checks that `ai_enabled` is true on the profile
  3. checks the quota in an `ai_usage` table
  4. calls the provider with server-held keys, streaming the response
  5. records the tokens used
- Keys never ship in the app.
- Optionally put Cloudflare AI Gateway in front for logging and caching later.
- This is one function, not a service.

**What would change my mind:** if the chosen models are on Amazon Bedrock (for example Nova), the function calls Bedrock with an IAM key. It stays the same function.

### D13. User-owned backups: an automatic plain-text backup folder on the Mac, plus export to iCloud Drive from iOS. No Dropbox or Google Drive APIs in v1.

**Reasoning**
- On Mac:
  - Write hourly and daily rotating snapshots, both into the app's container and into a user-chosen folder.
  - The default folder is in iCloud Drive (`Carrel Backups/`).
  - Each snapshot is one Markdown file per chapter, notes as Markdown, a `project.json`, and the raw `.automerge` files.
  - If the user picks a folder inside Dropbox or Google Drive, their desktop client syncs it with zero integration work for us.
- On iOS: write the same backup into the iCloud Drive app container, plus a manual "Export everything" action.

**Rejected alternative:** direct Dropbox or Google Drive API integrations. They add OAuth, review and maintenance for little gain over choosing a folder.

---

## 2. Sync design in one picture

```
Device (Mac/iPhone)                         Supabase                         AWS (separate account)
┌───────────────────────────┐   push/pull  ┌─────────────────────────┐ nightly ┌──────────────────────┐
│ Editor ⇄ Automerge docs   │◀────────────▶│ docs, doc_changes (bytea)│────────▶│ S3 vault: versioning │
│ SQLite (bytes + indexes)  │  HTTPS+JWT    │ doc_snapshots (Storage) │  job    │ + Object Lock 35 d    │
│ Local backup folder (MD)  │  Realtime     │ work_members (RLS)      │         │ pg_dump, docs, MD, audio│
│ Local notifications       │  "poke"       │ Auth, Edge Functions    │         └──────────────────────┘
└───────────────────────────┘               │  ai-proxy, push, backup │
                                            └─────────────────────────┘
```

**Sync loop**
1. Local edits are appended as Automerge changes.
2. A background task does `POST doc_changes` with the batch, deduplicated by change hash.
3. Clients subscribe to a Realtime "poke" for documents they can access, then `GET` changes since their cursor.
4. Above N changes, a client uploads a compacted snapshot, and the server marks the older chunks as covered. They are not deleted until after the vault has them.

---

## 3. What we can promise the author (plain language)

1. **"Every word is saved on your device within a second, even offline."**
2. **"When you're online, it is copied to our servers within seconds, and your other devices merge it automatically. You never get duplicate 'conflicted' copies."**
3. **"Nothing you write is ever overwritten. You can go back to any earlier moment of any chapter, and you can save named drafts ('Draft 2, before the ending rewrite') of a chapter or the whole book."**
4. **"Deleted chapters, notes and ideas stay in Trash for 30 days."**
5. **"Every night we copy everything to a second, locked backup at a different provider. Even we cannot delete it for 35 days."**
6. **"Your Mac also keeps its own plain-text backup in a folder you choose, readable without our app."**
7. **"You can export your whole library at any time as Markdown, DOCX, EPUB or PDF."** Formats are decided by the import/export researcher.
8. **"We never train AI on your writing."**

Promise 3 holds as long as history is not pruned. Policy: keep full history, and only ever compact storage, not history, unless a user explicitly asks.

---

## 4. Cost model (backend only; excludes the AI spend and the $99/yr Apple developer fee)

**Assumptions [A]**

| Per active user | Size |
|---|---|
| Text and CRDT history | about 5 MB |
| Audio | about 50 MB per year |
| Egress | about 100 MB per month |

The database holds change chunks. Compacted snapshots live in Storage.

**Prices [V]**
- Supabase Pro: $25, which covers a Micro instance.
  - Database over 8 GB: $0.125/GB.
  - Storage over 100 GB: $0.0213/GB.
  - Egress over 250 GB: $0.09/GB.
  - Compute: Small $15, Medium $60.
- S3: about $0.023/GB-month [A].

| Users | Supabase | Compute | S3 vault (incl. versions) | Total per month |
|---|---|---|---|---|
| 1 | $25 (Pro) | Micro (included) | ~$0.10 | **~$25** |
| 100 | $25 | Micro | ~$0.50 | **~$26** |
| 1,000 | $25. DB ~5 GB, storage ~55 GB, egress ~100 GB, all included | Small (+$5) | ~$3 | **~$35** |
| 10,000 | $25, plus storage ~$9 and egress ~$67 | Medium (+$50) | ~$30 | **~$185** |

**Notes on the table**
- At 10,000 users the database is about 50 GB, which pushes it about $5 over the included 8 GB. Storage is about 550 GB and egress about 1 TB.
- The one-user figure assumes Free is not used in production, because Free projects pause after a week of inactivity and have no backups [V].
- Add $100/mo for point-in-time recovery once there are paying users [V, price]. It is optional, because the CRDT history plus the vault already give point-in-time restore of content.
- For comparison, Cloudflare all-in would be about $5–$40/mo across the same range, at the cost of building our own auth.

---

## 5. Proposed intents

### F1. Spike: Automerge on Apple platforms
- **Tier:** foundation
- **Goal:** Prove that automerge-swift can back a long-form editor: text with marks, a 150K-word book, two-device merge and history checkout. Settle D3 or trigger the Loro or paragraph-merge fallback.
- **In scope:**
  - a throwaway macOS/iOS app
  - a binding to the editor engine chosen by the client researcher
  - performance measurements
- **Out of scope:**
  - networking (exchange the bytes by file)
  - UI polish
- **Acceptance criteria:**
  - A 150K-word document loads in under 1 s and typing latency is under 16 ms per keystroke on an M1 Mac and a recent iPhone. Numbers are recorded.
  - Concurrent offline edits on two copies merge with no lost text, and the marks survive.
  - The document can be checked out at an earlier set of heads, and that renders the old text.
  - The marks round-trip with automerge JS (a Node script reads the Swift-written marks).
  - A written go or no-go, with numbers, is added to the intent.
- **Depends on:** the client researcher's editor choice

### F2. Supabase project and environments
- **Tier:** foundation
- **Goal:** Stand up dev and prod Supabase projects with the schema managed as migrations in the repo, and Pro on prod.
- **In scope:**
  - Supabase CLI migrations
  - region choice
  - secrets handling
  - CI that applies migrations
- **Out of scope:** feature tables beyond `profiles`
- **Acceptance criteria:**
  - `supabase db reset` locally reproduces prod's schema.
  - Migrations run in CI against dev.
  - Prod is on Pro in the region chosen in Q1.
  - The service key exists only in function secrets.
- **Depends on:** none

### F3. Auth: Sign in with Apple and email OTP
- **Tier:** foundation
- **Goal:** Users sign in on Mac and iPhone with Apple, or with an email code, and get a Supabase session.
- **In scope:**
  - native Sign in with Apple via `signInWithIdToken`
  - email OTP
  - a `profiles` row
  - storing the Apple name on first sign-in
  - session refresh
  - the app works signed out (local-only mode) until the user wants sync
- **Out of scope:**
  - passkeys
  - Google sign-in
- **Acceptance criteria:**
  - Both methods produce a session on macOS and iOS.
  - The name is persisted on first Apple sign-in.
  - The app is fully usable offline and signed out, and signing in later uploads existing local work.
  - RLS denies access to another user's profile (there is a test).
- **Depends on:** F2

### F4. Local manuscript store
- **Tier:** foundation
- **Goal:** Implement the `ManuscriptStore` protocol over Automerge bytes plus SQLite indexes: a project document, chapter documents and an inbox document, with stable UUIDs. All writes are persisted locally within 1 s.
- **In scope:**
  - the document model (D3)
  - the save debounce
  - derived indexes (titles, word counts, entity names)
  - soft delete into the trash
- **Out of scope:**
  - networking
  - editor UI
- **Acceptance criteria:**
  - Killing the app 1 s after typing loses nothing (an automated test).
  - The trash restores chapters, notes and inbox items.
  - Indexes rebuild from the document bytes alone.
  - The protocol has no Automerge types in its public API.
- **Depends on:** F1

### C1. Device sync service
- **Tier:** core v1
- **Goal:** Sync documents between a user's devices through Supabase using append-only change chunks and a cursor pull, with a Realtime poke.
- **In scope:**
  - `docs`, `doc_changes` and `doc_snapshots` tables with RLS
  - Edge Functions or RPC for push and pull
  - background sync on iOS and macOS
  - compaction uploads
  - a sync-status UI ("Saved on this device", "Synced")
- **Out of scope:**
  - other users
  - live cursors
- **Acceptance criteria:**
  - Edits made offline on both an iPhone and a Mac merge correctly once both reconnect (an end-to-end test).
  - Pushes are idempotent: a re-sent chunk is not duplicated.
  - A new device bootstraps from snapshot plus tail.
  - The server never deletes chunks not yet captured by the vault.
  - The sync indicator reflects the real state.
- **Depends on:** F3, F4

### C2. Version history and named drafts
- **Tier:** core v1
- **Goal:** Let the author browse earlier states of a chapter or book, compare them, restore them, and save named drafts.
- **In scope:**
  - a timeline of automatic checkpoints (by session or time)
  - named drafts that store heads plus a label, per chapter or per whole book
  - restore as a new change, never a rewind
  - a simple diff view
- **Out of scope:**
  - track changes or suggestions
- **Acceptance criteria:**
  - Any checkpoint from the last N months opens read-only.
  - Restoring keeps the current text in history.
  - Named drafts appear across devices.
  - A whole-book draft restores every chapter together.
- **Depends on:** F4, C1

### C3. Off-provider backup vault on S3
- **Tier:** core v1
- **Goal:** Make nightly immutable backups of everything to a separate AWS account, plus a tested restore runbook.
- **In scope:**
  - the S3 bucket (versioning, Object Lock in governance mode, 35 days, lifecycle rules)
  - a scheduled function or GitHub Action that runs pg_dump, document export, Markdown rendering and incremental Storage copy
  - alerting on failure
  - a restore script
- **Out of scope:** cross-region replication
- **Acceptance criteria:**
  - The job runs nightly and alerts on failure.
  - The backup cannot be deleted with the job's credentials.
  - A quarterly restore drill into a scratch project succeeds (the runbook is in the repo).
  - Markdown copies are readable without the app.
- **Depends on:** C1

### C4. Local and user-owned backups
- **Tier:** core v1
- **Goal:** Have the Mac write rotating plain-text backups to a user-chosen folder (iCloud Drive by default), and let iOS write the same to iCloud Drive and offer "Export everything".
- **In scope:**
  - hourly and daily rotation (for example 24 hourly, 30 daily)
  - Markdown, JSON and .automerge output
  - security-scoped folder bookmarks
  - a "last backup" indicator
- **Out of scope:**
  - the Dropbox and Google Drive APIs
  - DOCX, EPUB and PDF (the export researcher's area)
- **Acceptance criteria:**
  - The backup folder opens in Finder with readable chapter files.
  - Rotation keeps disk use bounded.
  - It works offline.
  - Choosing a folder inside Dropbox works without extra code.
- **Depends on:** F4

### C5. Account data export and deletion
- **Tier:** core v1
- **Goal:** Meet GDPR and App Store obligations: download all data as a ZIP, and delete the account in app.
- **In scope:**
  - an export ZIP of Markdown, JSON and audio
  - deletion that removes database rows and Storage, revokes the Sign in with Apple token, and purges from the vault when retention ends
  - a privacy policy draft
  - App Store privacy labels
- **Out of scope:** none listed
- **Acceptance criteria:**
  - The export contains every work, note, inbox item and audio file.
  - Deletion completes in app and is confirmed by email.
  - A deleted account cannot sign in and has no rows left.
  - The privacy labels are filed.
- **Depends on:** C1, C3

### C6. AI proxy with quotas
- **Tier:** core v1 (when AI ships)
- **Goal:** Provide a single Edge Function through which all LLM calls go, gated by AI opt-in and per-user quotas.
- **In scope:**
  - JWT and opt-in check
  - an `ai_usage` table
  - daily and monthly limits
  - streaming
  - provider keys held as secrets
  - no logging of prompt bodies
- **Out of scope:**
  - model choice
  - prompts
- **Acceptance criteria:**
  - The app binary contains no provider key.
  - A user with AI off gets 403.
  - A user over quota gets 429 with a reset time.
  - Usage is recorded per call.
  - Request bodies are not persisted.
- **Depends on:** F3

### C7. Ideas inbox with voice capture (iPhone/Mac)
- **Tier:** core v1
- **Goal:** Quick capture of text or voice into a synced inbox, with on-device transcription and the audio kept in private Storage.
- **In scope:**
  - the inbox document
  - recording to AAC
  - on-device transcription
  - upload to a private bucket
  - moving an item into a project
- **Out of scope:**
  - the Watch app
  - server transcription
- **Acceptance criteria:**
  - A capture works offline and syncs later.
  - The transcript appears without network.
  - Audio is playable on the other device.
  - A deleted item's audio goes to the trash and is purged after 30 days.
- **Depends on:** C1

### C8. Local goal reminders and the "What's new" changelog
- **Tier:** core v1
- **Goal:** Word and time goal reminders and celebrations as local notifications, plus an in-app changelog fed from a static JSON file.
- **In scope:**
  - `UNUserNotificationCenter` scheduling
  - a `changelog.json` in Storage
  - an unseen badge
- **Out of scope:** APNs
- **Acceptance criteria:**
  - Reminders fire with no network.
  - The changelog updates without an app release.
  - The user can disable each category.
- **Depends on:** F4

### L1. Sharing: read and comment
- **Tier:** later
- **Goal:** An author invites someone by link or email. The shared work appears in the recipient's library, read-only or with comments. Comments live in a per-work comments document anchored to text marks.
- **In scope:**
  - `work_members` with roles and RLS
  - invitations
  - the comments document
  - revoking access
- **Out of scope:**
  - editing by others
  - live presence
- **Acceptance criteria:**
  - A recipient sees the work after accepting.
  - A reader cannot push to any document (an RLS test).
  - A commenter can push only to the comments document.
  - Revoking removes the work on the recipient's next sync.
- **Depends on:** C1, F1 (comment anchors)

### L2. Collaborator push notifications (APNs)
- **Tier:** later
- **Goal:** Notify about comments, invites and edits through APNs, with digesting and per-category opt-out.
- **In scope:**
  - a device token table
  - a trigger and queue feeding an Edge Function
  - a .p8 token-auth client
  - the digest rule
- **Out of scope:** marketing pushes
- **Acceptance criteria:**
  - A comment produces a push within 1 minute.
  - Invalid tokens are pruned.
  - Opting out is honoured.
  - No manuscript text appears in the push payload.
- **Depends on:** L1

### L3. Async co-editing (editor role)
- **Tier:** later
- **Goal:** Editors can change the text, and changes merge through the same CRDT sync, attributed per author and visible in history.
- **In scope:**
  - the editor role
  - an actor-to-user mapping
  - attribution in the history view
- **Out of scope:**
  - live cursors
  - suggestion or track-changes mode
- **Acceptance criteria:**
  - Two users' offline edits merge.
  - History shows who changed what.
  - The owner can restore any pre-edit checkpoint.
- **Depends on:** L1, C2

### S1. Real-time co-editing and presence
- **Tier:** stretch
- **Goal:** Live edits and cursors between online collaborators, first via Supabase Realtime Broadcast, with a Cloudflare Durable Object room as the fallback.
- **In scope:**
  - a latency and quota spike
  - a presence UI
  - relaying Automerge sync messages
- **Out of scope:** changes to persistence
- **Acceptance criteria:**
  - Median edit-to-visible time is under 300 ms between two clients.
  - Presence shows who is in each chapter.
  - Persistence is unchanged: the C1 tables remain the truth.
- **Depends on:** L3

### S2. Watch voice capture
- **Tier:** stretch
- **Goal:** Record an idea on Apple Watch and have it land in the inbox.
- **In scope:**
  - recording on the watch
  - handing the file to the iPhone, or uploading it directly
- **Out of scope:**
  - transcription on the watch
  - a CRDT on the watch
- **Acceptance criteria:**
  - A capture made with the phone absent is delivered later.
  - The transcript is produced on the phone.
- **Depends on:** C7

### S3. Android and web reader access
- **Tier:** stretch
- **Goal:** Read-only access for non-Apple devices. **First test whether a synced EPUB export is enough for e-ink readers before building an app.**
- **In scope:**
  - an "auto-export EPUB to a cloud folder" option, or
  - a minimal reader that signs in by email OTP, pulls snapshots and renders Markdown server-side or with automerge JS
- **Out of scope:** editing
- **Acceptance criteria:**
  - The author can open their latest chapters on a Boox-style device, by either route.
  - No access path bypasses RLS.
- **Depends on:** C1, the export work

### S4. Passkeys
- **Tier:** stretch
- **Goal:** Passkey sign-in once Supabase support is confirmed.
- **In scope:** not specified
- **Out of scope:** not specified
- **Acceptance criteria:** register and sign in with a passkey on macOS and iOS.
- **Depends on:** F3

---

## 6. What I need from the client and editor researcher

1. Does the chosen editor engine expose edit operations (inserts and deletes with ranges and attributes) so we can apply them to an Automerge Text and back? A full-replace-only engine breaks D3.
2. The local persistence library (GRDB is suggested).
3. Background task budgets on iOS for sync and backup.
4. The speech-to-text API and whether it can run on watchOS.
5. Whether the Android reader is a real app or the EPUB route (S3).

---

## 7. Open questions for the owner

1. **Data region.** EU (Frankfurt) or US? Suggested default: the region nearest the first user; EU if in doubt, because it is GDPR-friendlier.
2. **Is Apple-only acceptable forever?** If yes, with no Android, web or non-Apple collaborators, CloudKit becomes viable at $0. Suggested default: no; keep Supabase.
3. **Budget.** Is about $25/mo from day one acceptable, with about $100/mo added for PITR once paid users exist? Suggested default: yes; PITR only once paid.
4. **Audio retention.** Keep voice memos forever, or delete audio N days after the transcript is accepted? Suggested default: keep until the user deletes; offer "auto-delete audio after 90 days" as a setting.
5. **End-to-end encryption.** Is it ever a marketing requirement? Suggested default: no; promise "no AI training, no staff reading", not E2EE.
6. **Backup vault retention.** 35 days immutable, 1 year total? Suggested default: yes.
7. **"A dropbox".** Did the owner mean an ideas inbox, or Dropbox integration? Suggested default: an inbox, with Dropbox supported only by choosing the backup folder.

---

## 8. Sources

**Pricing and platforms**
- Supabase pricing: https://supabase.com/pricing [V]
- Supabase backups and PITR: https://supabase.com/docs/guides/platform/backups [V]
- Supabase Sign in with Apple: https://supabase.com/docs/guides/auth/social-login/auth-apple [V]
- supabase-swift: https://github.com/supabase/supabase-swift [V]
- Supabase–Triplit announcement: https://supabase.com/blog/triplit-joins-supabase [V]
- Firebase pricing: https://firebase.google.com/pricing [V]
- Cloudflare Workers pricing: https://developers.cloudflare.com/workers/platform/pricing/ [V]
- Cloudflare R2 pricing: https://developers.cloudflare.com/r2/pricing/ [V]
- Cloudflare R2 S3 API compatibility (no versioning or Object Lock): https://developers.cloudflare.com/r2/api/s3/api/ [V]
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/ [V]
- Cloudflare D1 pricing: https://developers.cloudflare.com/d1/platform/pricing/ [V]
- Cloudflare D1 Time Travel: https://developers.cloudflare.com/d1/reference/time-travel/ [V]
- Cloudflare Durable Objects pricing: https://developers.cloudflare.com/durable-objects/platform/pricing/ [V]
- AWS S3 FAQs: https://aws.amazon.com/s3/faqs/ [V]
- AWS S3 pricing: https://aws.amazon.com/s3/pricing/ (table not retrieved)
- S3 rate, third-party guide: https://www.manageengine.com/cloudspend/articles/s3-pricing-guide.html [A]
- AWS DynamoDB on-demand pricing: https://aws.amazon.com/dynamodb/pricing/on-demand/
- AWS Cognito pricing: https://aws.amazon.com/cognito/pricing/ [V]
- AWS Lambda pricing: https://aws.amazon.com/lambda/pricing/ [V]
- Neon pricing: https://neon.com/pricing [V]
- Fly.io pricing: https://docs.fly.io/about/pricing [V]
- Hetzner cloud: https://www.hetzner.com/cloud/regular-performance/ [V]
- Backblaze B2 pricing: https://www.backblaze.com/cloud-storage/pricing [V]

**Apple**
- CloudKit: https://developer.apple.com/icloud/cloudkit/ [V]
- Designing a CloudKit database: https://developer.apple.com/documentation/cloudkit/designing-and-creating-a-cloudkit-database [partly V]
- CloudKit JS: https://developer.apple.com/documentation/cloudkitjs [V, still documented]
- CKSyncEngine: https://developer.apple.com/documentation/cloudkit/cksyncengine [OS versions A]
- Guideline 4.8 discussion: https://developer.apple.com/forums/thread/765145 [V, forum quote]
- APNs connection (HTTP/2): https://developer.apple.com/documentation/usernotifications/establishing-a-connection-to-apns [V]
- APNs on Workers: https://npmjs.com/package/@fivesheepco/cloudflare-apns2 [V, exists]

**CRDTs and sync engines**
- Automerge 3: https://automerge.org/blog/automerge-3/ [V]
- Automerge rich text: https://automerge.org/blog/rich-text/ [V]
- automerge-swift: https://github.com/automerge/automerge-swift [V]
- automerge-repo-swift: https://github.com/automerge/automerge-repo-swift [V]
- automerge-repo releases: https://github.com/automerge/automerge-repo/releases [V]
- Loro: https://github.com/loro-dev/loro [V]
- loro-swift: https://github.com/loro-dev/loro-swift [V]
- Loro rich text: https://loro.dev/blog/loro-richtext [V]
- YSwift: https://github.com/y-crdt/yswift [V]
- Yrs releases: https://github.com/y-crdt/y-crdt/releases [V]
- y-sweet: https://github.com/jamsocket/y-sweet [V]
- Jamsocket joining Modal: https://modal.com/blog/jamsocket-is-joining-modal [V]
- Hocuspocus: https://github.com/ueberdosis/hocuspocus [V]
- Tiptap pricing: https://tiptap.dev/pricing [V]
- PartyKit releases: https://github.com/cloudflare/partykit/releases [V]
- PowerSync pricing: https://www.powersync.com/pricing [V]
- PowerSync Swift SDK: https://github.com/powersync-ja/powersync-swift [V]
- Electric acquisition by Databricks: https://www.techtarget.com/data-technologies/news/366649200/Databricks-Electric-acquisition-adds-embeddable-PostgreSQL [V]
- Zero 1.0: https://www.infoq.com/news/2026/06/zero-version-1/ [V]
- Zero, when to use: https://zero.rocicorp.dev/docs/when-to-use [V]
- Ditto pricing: https://www.ditto.com/pricing [V]
- Ditto Swift package: https://github.com/getditto/DittoSwiftPackage [V]
- Jazz: https://github.com/garden-co/jazz [V]
- convex-swift releases: https://github.com/convex/convex-swift/releases [V]
- Instant pricing and shutdown notice: https://www.instantdb.com/pricing [V]
