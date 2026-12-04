# Carrel Writer architecture

**Status:** facts were re-verified on 2026-12-03; details are in each research report's "Verification addendum". These are proposed decisions, reconciled from five research reports (2026-12-03). The two early spikes (intent 004 and intent 006) may change the editor and document-format decisions. Each such decision names its fallback.

Carrel Writer is a writing app for novelists, built first for one writer (the first user) by one developer working with AI agents. The macOS and iPhone apps are the product. Everything else serves them.

**What makes it different:** it is minimal on the surface and deep underneath, and easy to understand. It is a place to write, a worldbuilding tool and a research tool in one. Jotted notes become useful story pieces, and everything just works across the author's devices. No single feature is the pitch; highlighting world names in the prose is one feature among many.

## Product principles

1. **Never lose a word.** Saved on the device within a second; the network is never on the save path; nothing is silently overwritten; any earlier version can be restored.
2. **Light by default.** An entry starts as one field plus tags; no empty forms; detail appears only on request.
3. **The author writes the book.** AI is invisible until switched on, then asks, notes and comments but never drafts prose. Text origin is recorded.
4. **No lock-in.** Open, documented formats; export everything any time; a readable backup in a folder the author owns.
5. **Native, calm and offline-first** on Mac and iPhone.
   - **Nothing technical unless necessary.** No sync settings, file formats, version numbers or progress bars in everyday use. If the app can decide, it does not ask.
6. **Encourage, never guilt.** Weekly rhythm, rest days, no "streak lost".
7. **Simple enough for one developer.** Few vendors, one sync mechanism, and work done on the device wherever possible.
8. **Leave the door open** for collaboration and a web reader, without building them first.

## Decisions

Sources are `docs/research/<name>.md`: *client*, *data*, *ai*, *interop*, *product*.

| Area | Decision | Why | Main rejected alternative | Source |
|---|---|---|---|---|
| Clients | Native SwiftUI apps from one multiplatform target (macOS, iOS); a watchOS companion later. | Native feel; shared logic stays portable in a Swift package. | Electron/Tauri, React Native, Flutter | client D1 |
| Web | No web editor. A read-only web reader with private feedback links comes later as the first collaboration step. | Beta readers will not install a Mac app. A web editor would double the work. | A full web app now | client D2, product D31 |
| Editor | ProseMirror (TypeScript) in one reused WKWebView per window, behind a typed message bridge. Native SwiftUI handles everything around the text. Gated by device spike intent 006. Known risk: none of the leading Apple-native prose apps (Bear, Craft, Day One) uses a web editor, and Notion is moving its editor to native. | Decorations, comments, suggestions, the CRDT binding and the web reader come from one bundle. | TextKit (2, or 1). This is the fallback if intent 006 fails. | client D3 |
| Document format | **On disk and on the wire:** a CRDT document per chapter, one per work (structure, notes, to-dos), one per World (entries) and one per user (inbox). Automerge is the lead candidate and Loro the second; intent 004 compares both and picks one. **Read model:** a documented, versioned *ChapterDoc* JSON schema that matches the ProseMirror schema. Golden fixtures keep Swift and TypeScript in agreement. Highlights are never stored. Comments are anchored by CRDT cursors in a separate comments document. | The CRDT merges offline edits without loss and gives history and co-editing from one mechanism. The JSON schema gives non-UI code one stable shape. Verified: automerge-swift 0.7.2 has no Linux build and no public blocks or spans API yet (PR 249 is open); `@automerge/prosemirror` 0.2.0 is beta, and a leaf block such as a scene break crashes its load; Loro has an active ProseMirror binding (0.4.4) and Apple-only Swift bindings (1.19.1, still "experimental"). | ProseMirror JSON rows with conflict copies. This is the fallback if spike intent 004 fails. | data D3, client D3 |
| Where the CRDT runs | **In the WebView** (the candidate's WASM plus its ProseMirror binding) for the open document. **In Swift** (the candidate's Swift library, isolated in its own `CarrelCRDT` target) for storing, merging synced changes and reading. A Swift `ChapterReader` turns the bytes into ChapterDoc. | ProseMirror steps never cross into Swift. Export, word counts, search, name matching and backups read ChapterDoc without the WebView. Neither candidate's Swift library builds on Linux, so the `CarrelCRDT` target is tested on a macOS runner. | The CRDT only in Swift, with edits sent across the bridge | reconciled |
| Provenance | An `origin` mark on text the author did not type: pasted from outside, imported, Carrel voice transcript, AI, or Apple Writing Tools. No mark means typed by the author. It is recorded from the first editor version. The authorship view and report come later. | Cannot be backfilled; also keeps pasted text out of word goals. | Marking every character, or tracking keystroke timing | ai D10, scoped down |
| On-device storage | GRDB/SQLite holds the CRDT document bytes, a change log and derived indexes (ChapterDoc cache, names, to-dos, word counts). Audio and images are content-addressed files. Deleted items stay in the trash for 30 days. | Mature, explicit migrations, Linux-testable (with a fake document codec). | SwiftData | client D4, data D4 |
| Sync | The server stores and relays append-only change chunks for each document and never merges them. The client runs its own push/pull loop with a cursor and a Realtime "poke", and uploads periodic snapshots. | A small loop we own; automerge-repo-swift is dormant. | Sync-engine products, CloudKit | data D3, client D5 |
| Backend | Supabase Pro (Postgres with RLS, Auth, Storage, Edge Functions, Realtime) in one region, EU (Frankfurt, the specific `eu-central-1` region) by default. It moves to Pro when sync ships to the first user. Email sign-in codes need a custom SMTP provider, because the built-in mailer reaches only team members. | One vendor for auth, permissions, storage and functions; Postgres is portable. | Cloudflare (no managed auth), CloudKit (Apple-ID-only, no server access) | data D1 |
| Backups (the S3 answer) | Layered: local save, then CRDT history, then the trash, then the server copy, then an **S3 vault** in a separate AWS account, filled incrementally each night (versioning plus Object Lock, 35 days locked, about 1 year in total; governance mode during setup, then compliance mode once a restore drill has passed, because governance mode can be bypassed by an admin), then a **user-owned backup folder** (a live Markdown mirror plus rotating `.carrel` archives, iCloud Drive by default). | S3 suits immutable copies but not auth or merging: vault, not backend. The folder removes the author's fear. | "S3 alone", or relying on Supabase's own backups | data D2, D5; client F9; interop C8 |
| Security | TLS everywhere, provider encryption at rest, Postgres RLS, the service key only in Edge Functions, provider keys never in the app. Google tokens stay on the device. No AI training, and AI providers run with zero retention. No end-to-end encryption in v1. | E2EE breaks AI, sharing, server backups and account recovery. | Opt-in E2EE now | data D7 |
| Accounts | Local-first. The author can write without an account. Signing in (Apple or an email code) is needed only to turn on sync, sharing or AI. Account deletion is available in the app. | Writing within 60 seconds, while keeping a path to sync. | Account first | product D33, data D6 |
| Collaboration | **v1:** comments by the author, plus imported and AI comments. **Later:** (1) a read-only reader plus a private read-and-comment link, no account needed; (2) sharing with app users as reader or commenter, a "Shared with me" shelf and push; (3) suggest-mode and editor roles merging through the CRDT; (4) Word round trip. **Held:** real-time co-editing. | Each step stands alone; none changes storage. | Real-time first | product D31, data D8–D9, interop D9 |
| Notifications | Local notifications for goal reminders, opt-in and off by default. APNs from an Edge Function for collaborator activity, bundled into digests. "What's New" is in-app only, from a static `changelog.json`. | Goals need no server; no marketing push. | Server-driven reminders | data D10, product D32 |
| AI gateway | One Supabase Edge Function, `ai-proxy`, checks the session, the opt-in flag and the quota, reads a **server-side routing table** (feature → provider, model, effort, limits), keeps versioned prompts and schemas, streams responses and logs only metadata. The gateway is provider-neutral, and no model is chosen yet. A blind bake-off on the first user's real material (intent 043) picks the model for each feature from a shortlist of Amazon, Google, OpenAI and Anthropic candidates, and optionally Mistral. It scores fiction-assistance quality, latency, cost, fiction content policy, EU residency and zero retention. The first research pass picked Claude Haiku on price and hosting, with no evidence of fiction quality, and the owner rejected that pick. A model used to wire up the gateway before the bake-off is a throwaway config row, not a decision. The whole-manuscript deep read runs on demand through the gateway, because no zero-retention half-price batch exists, and it is metered separately. If a Bedrock-hosted Claude model wins: use the EU geo profile, set retention to none by API in each EU Region, and check model access. | Keys off the device, enforced quotas, model swaps without an app release. | Direct calls from the app, OpenRouter, Amazon Ergo for inline features (it always reasons: 17.1 s to the first answer, verified; it stays a deep-read candidate) | ai D1–D2, data D12 |
| Opt-in rules | One Settings row is the only trace of AI until it is switched on. After that, each feature has its own switch. A project can be locked "Human-only", and individual items can be marked "Keep this out of AI". Apple Writing Tools is off in the editors (a per-web-view setting; system AI items such as Siri in the selection menu are outside Carrel's control). Spelling, dictation and voice notes are **not** AI and work with AI off. AI needs sign-in. | This meets the owner's "completely hidden" requirement. | Showing AI greyed out | ai D4, D17 |
| Import/export | Everything runs on the device in Swift; no pandoc. **v1 import:** Google Docs (Picker plus the Docs API with the `drive.file` scope; tabs become chapters), `.docx`, Markdown/Obsidian, text and RTF, and the archive. **v1 export:** the `.carrel` archive, `.docx` (manuscript and standard), EPUB 3, Markdown, text, HTML and PDF. **Later:** Scrivener, EPUB/AO3 downloads, Google refresh, Word review import and print PDF. | Covers the first user's tabs; hand-offs go through `.docx` or EPUB. | Two-way Google Docs sync | interop D1–D7 |
| AO3 | No automated access: there is no public API, and the terms forbid it. Import of the author's own AO3 downloads comes later. The copy-and-paste posting helper is **held** for the owner. | Legitimate and robust. | Scraping or posting bots | interop D10 |
| E-readers | EPUB export plus send-to-device (share sheet, Send to Kindle email, Save to Files into the Kobo Dropbox folder; no direct Boox or Kobo integration). For a seamless experience the owner chose an Android reader app that keeps itself up to date (intent 071, stretch); the manual send stays for Kindle and Kobo. | EPUB reaches every e-ink family; the app adds hands-off delivery on Android e-ink devices. | An OPDS feed (still a manual pull) | client D7, interop D11 |
| Repo layout | `apple/` (Xcode project plus the `CarrelKit` package: CarrelModel, CarrelCRDT, CarrelStore, CarrelSync, CarrelEditorHost, CarrelUI), `editor/` (TS: schema, plugins, CRDT binding, bridge, read-only reader build), `schema/` (JSON Schema plus golden fixtures for documents, CRDT bytes, word counts and the name-matching corpus), `backend/` (Supabase migrations, Edge Functions, vault job and restore runbook), `docs/`, `intents/`. | Everything except the UI, the WebView host and the CRDT-linking targets (`CarrelCRDT` and what depends on it) tests on Linux. | Separate repos | client D6 |
| Build/release | GitHub Actions on Linux (Swift targets that do not link the CRDT library, editor, schema fixtures, migrations, EPUBCheck 5.4.0 with a Java runtime) plus a GitHub-hosted macOS runner for the CRDT-linking targets (free while the repo is public). Xcode Cloud builds for Apple and uploads to TestFlight. The first user installs through TestFlight. The public launch is through the App Store as a universal purchase. A Mac is required; the default is a Mac mini. | Cheap CI and no manual release steps. | GitHub macOS runners as the default for everything (kept only for the CRDT targets and compile checks) | client D9 |
| Minimum OS | iOS, iPadOS and macOS 26; watchOS 26. | Covers about 79% of iPhones and Intel Macs, and provides SpeechAnalyzer. | 27, which drops Intel Macs | client D9 |
| Cost | **Before sync:** $99 a year for Apple, plus a one-off Mac. **With sync:** about $25/month for Supabase Pro plus under $1 for S3. That is about $35/month at 1,000 users and about $250/month at 10,000 (Realtime messages and connections are included, and the vault is incremental; a full nightly dump would add about $100). AI costs, with the cheapest candidates, about $0.54 typical and $2.70 heavy per author per month; the final figure comes after the bake-off. The cap of about $1.50 per author applies to interactive features, and whole-manuscript deep reads are metered separately. Google Cloud and static hosting stay on free tiers. | Report estimates; the backend figures exclude AI. | Self-run server (cheaper, but on-call for one person) | data §4, ai App. A |

## Where the researchers disagreed and how it was settled

- **Chapter format.** *client*: ProseMirror JSON with conflict copies. *data*: Automerge. **Settled:** a CRDT document per chapter is canonical (Automerge is the lead candidate and Loro the second; intent 004 picks one), ChapterDoc is the read model, and the CRDT runs in JS for editing and in Swift for storage. Reason: conflict copies are what the author fears, and the CRDT also gives history and co-editing.
- **Spikes.** Two run in sequence. intent 004 tests both CRDT candidates, the bindings and the Swift reader off-device; intent 006 tests the WebView on the first user's devices. Fallbacks: the other candidate, then JSON with paragraph merge (intent 004); TextKit (2 or 1) with the CRDT in Swift (intent 006). The ChapterDoc schema survives all of them.
- **History.** *client*: a revision table. *data*: CRDT history plus named drafts. *product*: snapshots, milestones and compare. **Settled:** checkpoints are CRDT heads; chapter versions with compare are v1; whole-book drafts come later.
- **Backups.** Three designs became one folder (live mirror plus rotating archives), plus the S3 vault.
- **Notes editor.** *client*: SwiftUI `TextEditor`. **Settled:** the ProseMirror bundle, because coworking needs AI blocks, `origin` marks and CRDT text.
- **Comments.** *client*: marks in the text. *data*: a comments document. **Settled:** a comments document with cursor anchors, so commenters never write the manuscript.
- **Spelling.** *ai* assumed native text views (`setIgnoredWords`), which WKWebView lacks. **Settled:** Swift's checker results are drawn as decorations, ignoring world names.
- **Name matching.** *client*: TypeScript. *product*: system tokenizer rules. **Settled:** one Swift matcher, with async ranges to the editor; a TypeScript port is the fallback.
- **Autocomplete.** *product*'s ghost text after 3 characters, not *client*'s popup after 2. Reason: lighter.
- **Scenes.** *interop* wanted Part/Chapter/Scene nesting; *product* said no Scene objects. **Settled:** no Scene objects; titled scene breaks keep imported structure.
- **Archive chapter files.** Both Markdown and JSON; JSON wins on restore.
- **Watch.** No direct upload (*data*); the iPhone receives recordings, so the watch needs no sign-in.
- **AI pricing.** *ai*: AI in the plan. *product*: an add-on. Held for the owner (the held subscriptions proposal). Market check: entry tiers of writing apps sit at $40-60 a year, and full novel-writing apps cost $72-280 a year.
- **AI model.** *ai* picked a model on price and hosting. The owner rejected naming one. **Settled:** the gateway is provider-neutral, and the bake-off (intent 043) chooses.

## Known unverified facts to re-check before building

Everything else in the research reports was re-verified on 2026-12-03 (see each report's "Verification addendum"). What remains is listed here, together with what only a build can measure.

- **Format and editor:**
  - Automerge or Loro WASM memory and load time in WKWebView on iPhone. Only risk evidence exists (issue reports and WebKit bugs about iOS memory); intent 004 and intent 006 measure it.
  - Whether the Swift `ChapterReader` works on released automerge-swift by reading raw block markers, or needs PR 249 or a fork (intent 004). Saved size of typed prose for a 150k-word book (intent 004).
  - Dictation, IME, VoiceOver and autocorrect with invented names in the WebView. Whether the Writing Tools menu entry disappears on device, and whether a Writing Tools rewrite arrives as `insertReplacementText` (intent 006). Whether any native TextKit editor has a mature CRDT binding (not searched).
- **AI:**
  - Fiction-assistance quality, refusal rates on dark fiction, and thinking-off latency for every candidate. Only the bake-off settles them (intent 043). No benchmark measures good questions or editorial critique.
  - Amazon Ergo's latency at low effort. Mistral's retention terms and fiction policy. Whether Gemini offers zero retention. Apple Private Cloud Compute's context size and "no stored prompts" claim.
  - The EU Bedrock price table (it did not render; third parties give $0.10 / $0.50 for global Haiku, and EU geo endpoints add 10%).
  - EU AI Act marking dates, from law-firm sources only (the Official Journal text was not fetched). Whether KDP shows its AI disclosure to readers.
  - Not re-fetched: the whisper-1 shutdown date, OpenRouter and Vercel fee details, transcription prices, and the gpt-oss index score.
  - The size of the Harper WASM actually shipped (intent 054).
- **Backend:**
  - Streaming a Bedrock-hosted model through an Edge Function (no example found; intent 041), and APNs token auth from the Edge Runtime (intent 052).
  - Realtime latency (not published).
- **Platform and formats:**
  - The Google Picker flow: which OAuth client type and redirect work with `trigger_onepick` on iOS and on macOS, and a live check that comments work under `drive.file` (intent 030).
  - Whether CSS page breaks are honoured on the print-formatter PDF path (intent 034).
  - SpeechAnalyzer availability per device, and contextual strings on SpeechTranscriber (intent 037).
  - Background writes to third-party file providers on iOS (intent 013). Security-scoped bookmark behaviour.
  - Boox NeoReader's OPDS support. Whether AO3 downloads work again after its 2026 shutdown, and whether it offers downloads for the author's own works. Whether a Swift Scrivener parser exists.
  - Kobo and Kindle cannot run apps (not checked). OpenDyslexic's licence (believed SIL OFL). World Anvil's official prices. Whether Docs mobile can create tabs. Pacemaker's catch-up strategy. Interactive and Lock Screen widgets on Mac.
- **Only a build can measure:** per-keystroke latency, cold-open time, name-matcher and decoration timings, the bridge round trip, sync behaviour over a week of real use, and backup restore times.

## Owner questions that do not block any intent (defaults already applied)

| Question | Default applied | Recorded in |
|---|---|---|
| Mac hardware | Buy a base Apple-silicon Mac mini | intent 002 |
| A web-technology text surface inside the native app | Yes, decided by the device spike | intent 005, intent 006 |
| Distribution at launch | App Store universal purchase | intent 002, the held subscriptions proposal |
| Minimum OS | iOS, iPadOS and macOS 26; watchOS 26 | intent 002, intent 068 |
| Code licence | Proprietary-compatible dependencies, no GPL or AGPL (the repo is public) | intent 001 |
| Backup folder location | iCloud Drive / `Carrel Backups`, changeable | intent 013 |
| Data region | EU (Frankfurt) | intent 014, intent 041 |
| Apple-only forever, which would make CloudKit viable | No; keep Supabase | intent 014 |
| Backend budget | About $25/month once sync ships; point-in-time recovery only once there are paying users | intent 014 |
| End-to-end encryption | Not in v1 | intent 014 |
| Vault retention | 35 days locked, about 1 year in total; compliance mode after a restore drill | intent 029 |
| Audio retention | Keep until deleted; optional 90-day auto-delete | intent 037 |
| "A dropbox" | The ideas inbox; Dropbox only by choosing a folder | intent 035, intent 013 |
| Voice transcription with AI off | Always available, not treated as AI | intent 037, intent 042 |
| AI budget per author | About $1.50/month cap for interactive features, deep reads metered separately, free during beta | intent 041 |
| Should AI ever draft prose? | Never | intent 045, intent 046 |
| One Settings row as the only trace of AI | Yes | intent 042 |
| Existing AI notes when AI is turned off | Hidden, with "Delete all" | intent 042 |
| Legal review (AI policy, promise copy, authorship record, EU AI Act marking) | One review before public launch | intent 017, intent 042, intent 065 |
| Languages for grammar, prompts and name detection | English first; RTL and CJK handled correctly but not tuned | intent 022, intent 041, intent 054 |
| Where the first user's Google Docs chapter notes live | Child tabs become notes, re-mappable; check her real document | intent 030 |
| Google Cloud project and brand verification | Do it (`drive.file` is non-sensitive) | intent 030 |
| Self-published paperbacks | `.docx` hand-off to Vellum or Atticus; print PDF later | intent 063 |
| Archive chapter format: Markdown or JSON | Both; JSON wins on restore | intent 012 |
| Fan fiction as a first-class audience | World model from day one; shared-world UI later | intent 007, intent 055 |
| Daily streak or weekly rhythm | Weekly rhythm with rest days and grace; ask the first user | intent 038 |
| Celebration tone | Haptic and text; chime and confetti off | intent 038 |

## Considered and not filed

These were decided against, or left for demand, so that the catalogue stays focused. None of them is an owner ask in its own right.

- **Two-way Google Docs sync** (interop D2). Fragile, and it anchors the product to Google.
- **Automated AO3, Wattpad or Royal Road access** (interop D10, D11). No APIs, and the terms forbid it.
- **pandoc** (interop D7). GPL, and it does not run on iOS.
- **End-to-end encryption** (data D7). It would break recovery, AI and sharing.
- **Bring-your-own AI key** (ai D3).
- **AI prose drafting** (ai D8).
- **Hosted transcription** (ai D15).
- **A web editor** (client S4). Only if Windows demand appears.
- **Passkeys** (data S4). Available experimentally in Supabase (beta since 2026-05-28); they need our own domain plus Associated Domains.
- **An on-device or Private Cloud Compute AI tier** (ai AI-18). The bake-off may revive it. Private Cloud Compute needs OS 27, a managed entitlement, and is free only under the App Store Small Business Program with fewer than 2M first-time downloads.
- **Timeline and beat starters** (product P33, P36). Only if the first user asks.
- **RTF and ODT export, and yWriter and Plottr import** (interop L6). Only on demand.
- **Map import with pins** (ai AI-20). Part of the held AI reference images proposal's question.
