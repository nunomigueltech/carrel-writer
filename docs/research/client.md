> Research input, written 2026-12-03 by one of five independent researchers. Where it disagrees with `docs/architecture.md` or with an intent, those win. Its own proposed-intent IDs are cited from intents as `client <ID>`.

# Carrel Writer: client architecture research

Date: 2026-12-03. Scope: client-side technology and app structure. The cloud sync and backup backend is out of scope because another researcher is deciding it. This report only states what the client needs from it.

Evidence labels:
- **[V]** verified, with a source in the Sources section.
- **[A]** assumed or inferred, not verified this session.

Most research was done by four delegated searches. Their source quality is uneven: much of it is secondary sources, and Reddit coverage was thin. Treat the competitor-complaint evidence as weaker than the platform, API and pricing facts.

---

## 0. The recommendation in one paragraph

Build **native SwiftUI apps for macOS and iPhone**, plus later a watchOS companion, from one multiplatform Xcode project. The UI shell is native.

The **chapter editor is ProseMirror running in a WKWebView**, from one TypeScript bundle shared by Mac, iPhone and a future web reader. It talks to Swift over a small message bridge.

Chapter text is stored as **versioned ProseMirror JSON**. All app data lives in a **GRDB/SQLite** database on the device, behind a sync-adapter protocol. The app also writes an **automatic, human-readable Markdown backup**.

- **Web:** later, and narrow. Read-only share and beta-reader links come first. A full web editor waits for real demand from Windows users.
- **Android:** do not build an app now. Ship **EPUB export with send-to-device** instead.
- **The developer needs regular access to an Apple-silicon Mac before UI work starts.** The shared Swift package and the editor bundle can both be built and tested on Linux.

This partly disagrees with the owner's "native" lean. The window, sidebar, menus and everything around the text are native. The text surface itself is web technology, because every hard requirement on the roadmap pulls that way: hover-to-peek, comments, track changes, AI annotations, collaboration and a web reader. A device spike (intent F5) gates this choice and has a defined native fallback.

---

## 1. Decisions

### D1. Native SwiftUI on macOS and iOS. No cross-platform UI framework.
**Decision:** use one SwiftUI multiplatform app target for macOS 26+ and iOS 26+, with a watchOS companion target added later.

**Reasoning:**
- The hard constraint is "feels native and fast" on Mac and iPhone, for one developer.
- SwiftUI gives native menus, keyboard shortcuts, the sidebar, Spotlight/Share/Files integration, Apple's new design language and App Intents at no extra cost.
- Ulysses and Bear show that Apple-only writing apps can be sustained as products [V: Reedsy's Ulysses review; Bear FAQ].
- The parts that are portable across platforms (document format, editor, model logic) are kept portable separately (D2, D3), so a native shell does not lock anything in.

**Rejected:**
- **Electron or Tauri plus a web app.** It does not feel native on the Mac, it is weak on iPhone (Tauri mobile is young), and it competes with Scrivener and Ulysses on their weakest axis.
- **React Native or Flutter.** Text editing is exactly where these frameworks are weakest, and the Apple-native feel suffers.
- **Kotlin Multiplatform.** The shared code would be Kotlin, which is backwards for a Swift-first app [A].
- **PWA.** iOS PWAs have storage-eviction risk, which matters because the user is worried about losing files. Dabble's browser version warns that "data may be evicted" [V].

**What would change my mind:** evidence that most target customers are Windows users and that this decides adoption (see D2). Even then the answer would be a web editor alongside the Apple apps, not a replacement for them.

### D2. Web: no web editor now. Read-only share links later. A full web editor only if Windows demand shows up.
**Decision:** build no web app in v1. Keep the "later" tier option of a read-only web reader for share and beta-reader links. A web editor is a stretch item that only real Windows demand would justify.

**Reasoning:**
- Being Apple-only is the most common criticism of Ulysses. Competitors that sell on reach (Atticus, Campfire, Dabble, Plottr) stress Windows and cross-platform support [V].
- The gap writers complain about is *Windows*, not *a browser* specifically [V, with weak evidence].
- Browser-only tools draw complaints about data safety and offline use: Novelcrafter cross-device loss reports, Reedsy Studio having no offline mode, LivingWriter losing access when a subscription lapses [V].
- Share and beta-reader links are a feature competitors actually ship: Reedsy Studio has expiring, chapter-limited links, and Dabble has read-only collaborators [V]. A reader-friendly link with no account is the cheap, high-value web piece.

**Architect now so the web stays possible:**
- (a) Make the editor a framework-free TypeScript bundle. A web reader can then render chapters with the same schema in read-only mode.
- (b) Store a documented, versioned JSON document format, not an Apple-only archive such as NSAttributedString, RTF or SwiftData.
- (c) Use client-generated UUIDs for every record and keep a server-neutral sync protocol (D5).
- (d) Ask the sync researcher for a backend that a browser can read with a scoped token.

**Rejected:**
- **Web now.** It doubles the surface area for one developer and adds the data-safety risks writers complain about.
- **Never.** That gives up sharing and collaboration, which are on the owner's list (capability 10).

**What would change my mind:** sign-ups or waitlist data after launch showing many Windows users, or the owner prioritising collaboration with Windows-using editors.

### D3. Editor engine: ProseMirror in WKWebView, gated by a device spike. Document model: versioned ProseMirror JSON, one document per chapter.
**Decision:** use raw ProseMirror (the `prosemirror-*` packages, MIT licence) in a TypeScript bundle, hosted in one reused WKWebView per window on macOS and iOS. Each chapter is its own ProseMirror document.

**The schema starts small:**
- Nodes: `doc`, `paragraph`, `heading`, `scene_break`, `blockquote`, plus `hard_break` and `text`.
- Marks: `em`, `strong`, `strike`, `underline`, `link`.
- Later marks: `comment` (by id), `insertion`/`deletion` for suggestions, and `annotation` (AI notes, by id).

**Entity highlights are not stored in the document.** They are ProseMirror *decorations* computed from the world-entity name list. This keeps the manuscript clean and the highlights always current.

**Reasoning (requirement by requirement):**
- **Decorations, hover and peek.** ProseMirror has first-class decorations, node views and widget decorations, and it exposes DOM coordinates for popovers. SwiftUI `TextEditor` with AttributedString exposes no layout, no hover and no attachments [V: Apple DevRel forum reply; WWDC25 session 280]. WWDC26 added no `TextEditor` APIs. Apple points people who need more control to `UITextView`/`NSTextView` [V: WWDC26 session 370; session 269 notes].
- **Autocomplete.** A standard ProseMirror suggestion plugin, positioned with `coordsAtPos`.
- **Comments, track changes and AI annotations.** Marks plus ProseMirror's step mapping, which is well-trodden ground. Tiptap shows the pattern, but its Comments and Collaboration are paid and cloud-tied [V]. We build them ourselves on raw ProseMirror.
- **Real-time collaboration.** y-prosemirror is the most mature rich-text CRDT binding [V]. Loro-prosemirror is a younger alternative [V]. No native TextKit editor has a mature CRDT binding [A], and loro-swift and yswift are experimental or stale [V].
- **Web reader.** The same bundle runs in read-only mode.
- **Long manuscripts.** Each document is a 3-10k-word chapter, which is a small size for ProseMirror [A, to be measured in F5].
- **One developer working with AI agents.** Agents know ProseMirror and TypeScript very well [A]. The bundle can be developed and tested on the Linux VM with Playwright's WebKit build, so the Mac is only needed for integration [A: Playwright WebKit approximates WKWebView but not iOS keyboard behaviour, which is why F5 exists].

**Known risks, which the spike must test:**
- WKWebView text input on iOS has a history of bugs: autocorrect regressions, inconsistent predictive-bar behaviour when JS changes the selection, WebContent crashes in autocorrection, and inline predictions on Mac [V: WebKit bug and Apple forum].
- Dictation, IME, VoiceOver, keyboard avoidance and undo integration are unverified [A].
- Wikimedia moved its iOS editor from a webview to native because of webview bugs [V], so this risk is real.

**Native options considered:**
- **TextKit 2 (`NSTextView`/`UITextView` wrapped for SwiftUI).** This is the fallback. iOS/macOS 27 added viewport rendering surfaces and public layout-controller delegate conformance [V: WWDC26 session 370]. But TextKit 2 has a documented history of long-document scrolling and height bugs, and Keith Blount (Scrivener) says it is "not yet ready" for document editing [V: Krzyżanowski 2025; mjtsai]. Comments, suggestions, collaboration and a web reader would all be custom work, and nothing could be shared with a web reader.
- **SwiftUI `TextEditor(AttributedString)`.** Good for simple notes fields, which is where we use it: entity descriptions and chapter notes. It is not suitable for the manuscript editor, because it has no layout access and no attachments [V].
- **STTextView.** GPL-3.0 or a commercial licence, and aimed at code editing [V].
- **Runestone.** iOS only, aimed at code [V].
- **RichTextKit.** Its author says it will not continue in its current direction [V].
- **lexical-ios.** Pre-release, and its last activity was around April 2025 [V].
- **Tiptap.** It is MIT at the core, but it adds an abstraction layer, and the parts we would want later (comments, collaboration) are paid. Raw ProseMirror is simpler to reason about. Tiptap is a fine alternative if the developer prefers it, because its JSON is ProseMirror JSON.
- **CodeMirror 6.** A plain-text or Markdown editor, so it is wrong for WYSIWYG prose with marks.
- **Lexical web.** Viable, but a smaller ecosystem for collaboration and track changes than ProseMirror plus Yjs [A].

**Storage format:** chapter body = `{schemaVersion, doc: <ProseMirror JSON>}`. Swift mirrors the schema as Codable types. Swift computes word count and plain text so it never needs the webview (for exports, goals and search). Markdown is an export format, never the source of truth, because Markdown cannot hold comment or suggestion marks.

**What would change my mind:** F5 failing on iPhone. The criteria are: typing lag with a 10k-word chapter on an iPhone 12-class device, dictation or autocorrect being unusable, or VoiceOver being broken. In that case, fall back to TextKit 2 per chapter. That means a Codable attributed-ranges model converted to and from the same JSON schema. The stored format stays the same, which is the point of fixing the format first.

### D4. Local persistence: GRDB (SQLite) as the system of record, plus an automatic readable backup.
**Decision:** one SQLite database per library, accessed through GRDB 7.

**What it holds:**
- **Structured data:** projects, chapters (ordered), chapter notes, entities, tags, links, inbox items, word-count events and goals.
- **Chapter bodies:** in a `chapter_body` table as JSON text with a revision counter and content hash, plus a `chapter_revision` table of snapshots for local version history.
- **Audio and images:** stored as content-addressed files next to the database.

On top of that, a background exporter keeps a **plain Markdown copy of every project** in a folder the user picks (default: iCloud Drive or Files). This answers "is my work safe" independently of any cloud backend.

**Reasoning:**
- SwiftData is still weak in iOS/macOS 27. propertiesToFetch still fetches every property, ModelActor sometimes runs on the main thread, and there is no CloudKit shared/public sync. Its custom DataStore API is poorly documented [V: mjtsai; Apple forums]. It also ties the sync design to CloudKit.
- GRDB is mature, gives explicit transactions and migrations, and has full-text search (FTS5) for entity and manuscript search. It runs on Linux and Android (7.10) [V], so the store layer can be tested in Linux CI.
- If the sync researcher picks CloudKit, Point-Free's **SQLiteData** (1.0+, built on GRDB, with a CloudKit SyncEngine and sharing [V]) slots on top without a rewrite.

**Rejected:**
- **SwiftData.** See above.
- **Core Data.** Gets no new investment, and its CloudKit sync is opaque [V/A].
- **Plain files or a document package as the source of truth.** iCloud Drive file conflicts cause trouble: Ulysses documents sync limits [V], and Scrivener has years of sync-conflict threads [V]. Files also make indexing and integrity harder. We keep the trust benefit of files through the readable backup.
- **A CRDT as the on-device store.** The Swift bindings are experimental [V]. Add a CRDT per chapter later, for collaboration only.

**What would change my mind:** the sync researcher choosing a backend whose SDK mandates its own store, for example a Realm-like or Replicache-like design. Even then, keep GRDB as the store and write an adapter.

### D5. The interface the client requires from the sync layer (the backend is not chosen here)
The client depends only on a Swift `SyncAdapter` protocol:

```swift
push(changes: [Change]) async throws -> PushResult
pull(since: Cursor?) async throws -> (changes: [Change], cursor: Cursor)
uploadBlob(hash: String, from url: URL)
downloadBlob(hash: String, to url: URL)
```

Requirements on the backend:
1. Client-generated UUIDv7 IDs for every record.
2. A local outbox filled in the same transaction as each write. Records are `(id, table, op, changed fields, base revision, HLC timestamp)`.
3. Soft deletes (tombstones) that are kept longer than the longest offline period, plus a full-resync fallback when the server cursor expires.
4. Conflict policy:
   - Metadata: last-writer-wins per field by hybrid logical clock.
   - Chapter bodies: **never silently overwrite**. A concurrent edit keeps both versions as a conflict copy until CRDT collaboration exists.
5. Blob transfer that is content-addressed, resumable and quota-aware.
6. A schema version on every record.
7. The app never blocks on the network, and sync status and errors are shown in the UI.
8. Readable by a browser with a scoped, read-only token (for D2 share links).
9. An upgrade path for chapter bodies to carry a CRDT update stream (Yjs or Loro binary) for later real-time collaboration.

### D6. Shared code and repo layout
**Decision:** one monorepo, laid out as follows.

```
apple/
  CarrelWriter.xcodeproj           # multiplatform app target (macOS+iOS) + watchOS target (later)
  CarrelKit/  (SwiftPM package)
    CarrelModel      # pure Swift, Foundation only: domain types, doc schema Codable, word count,
                     #   Markdown/EPUB/DOCX export, entity name matching. Builds/tests on Linux.
    CarrelStore      # GRDB schema, migrations, repositories, outbox, revisions. Builds/tests on Linux.
    CarrelSync       # SyncAdapter protocol + adapters (backend TBD). Linux-testable with a fake.
    CarrelEditorHost # WKWebView host + typed bridge (Apple-only)
    CarrelUI         # shared SwiftUI views (Apple-only)
editor/              # TypeScript: ProseMirror schema, plugins, bridge protocol; builds editor.js bundle
                     #   copied into app resources; later also the web reader. Vitest + Playwright (WebKit).
schema/              # doc-format JSON Schema + golden fixtures shared by Swift and TS tests
android/             # (only if ever needed) Kotlin + Readium reader
.github/workflows/   # Linux CI: swift test (CarrelModel/Store/Sync), editor tests, schema fixture check
```

**Reasoning:**
- Everything except the UI and the webview host can be built and tested on the developer's Linux VM. That splits the work cleanly for AI agents.
- The golden fixtures in `schema/` make Swift and TypeScript agree on the document format. That shared format is the main thing that could quietly go wrong between the two languages.

**Rejected:**
- **Separate repos.** Too much overhead for one developer.
- **Tuist or XcodeGen.** Possibly later. The plain Xcode project plus a SwiftPM package is simpler [A].

### D7. Android e-reader: ship EPUB export with send-to-device, not an app.
**Decision:** build no Android app. Build a high-quality **EPUB 3 export**, styled for e-ink (high contrast, no colour, real chapter navigation). Add one-tap send flows:
- the share sheet;
- an email to Send to Kindle, which accepts DRM-free EPUB [V];
- Boox's push service (send2boox / push.boox.com, which accepts EPUB [V via a secondary source]);
- a Kobo Dropbox folder, which supports unprotected EPUB on Forma, Sage, Elipsa, Elipsa 2E and Libra Colour [V].

A later option is an **OPDS feed** served by the backend, which KOReader and Moon+ Reader can subscribe to on Boox [A].

**Reasoning:**
- Boox devices run Android 11-16 with Google Play. New models (Note Air6 C, Palma 3) ship Android 16 [V]. That means any existing reader app works.
- Kobo and Kindle cannot run apps at all [A]. EPUB covers every e-ink family, while an app covers only Boox.
- Only an always-in-sync reader with reading position would justify an app. A drafting author re-sending the file after each revision is acceptable [A].

**If an app is ever built:**
- Use Kotlin with the Readium Kotlin Toolkit. Its navigator is fragment-based, so it needs to be hosted in Compose [V].
- Target an e-ink-friendly UI: no animations, tap paging, black and white [A].
- Read EPUB or OPDS from the backend.
- Do **not** port Swift through the official Swift Android SDK (Swift 6.3 [V]) or Skip (free and open source since January 2026, but check the licence [V]). That is too much for a reader.

**What would change my mind:** the first user reading drafts daily on a Boox and finding re-sending painful. Then first try an OPDS feed, before building an app.

### D8. Apple Watch voice capture: a companion app that records on the watch and transcribes on the iPhone.
**Decision (stretch):** a watchOS 26+ companion app.

**How it works:**
- A big Record button records with a custom `AVAudioRecorder` session. The system recorder controller is modal only [V].
- The file goes to the iPhone with `WCSession.transferFile`, which is queued and survives disconnects. It cannot be tested in the Simulator, so test on paired hardware [V].
- The iPhone transcribes with **SpeechAnalyzer**, which is iOS 26+ and **not available on watchOS** [V]. Check its device and locale requirements [A].
- The clip and transcript land in the **Inbox** as an idea item. The audio is kept as a blob.

**Entry points:**
- A WidgetKit complication or Control.
- An App Intent ("Record idea"), so Siri and the Ultra's Action button can start a recording [A].

**Rejected:**
- **A standalone watch app with direct upload.** It needs authentication and backend work on the watch for no real gain to a solo writer [A].
- **Watch-side dictation as the primary path.** It is fine as a quick text fallback, but it loses the audio.

**Minimum hardware:** watchOS 27 dropped Series 6, 7, 8, Ultra 1 and SE 2 [V]. Target watchOS 26 so those models are still covered.

### D9. Hardware, build, CI and distribution
**Decisions:**
- **A Mac is required.** Xcode, signing, simulators and device debugging only run on macOS [A, a well-established fact]. Prefer buying an Apple-silicon Mac mini. The alternative is a rented cloud Mac: MacStadium is about $109/month, and Scaleway has a 24-hour minimum lease [V]. Remote UI debugging is slow. Until the Mac arrives, foundation work proceeds on Linux (D6).
- **Apple Developer Program:** $99/year, needed for TestFlight, CloudKit, device builds beyond 7-day signing, and the App Store [V].
- **CI:**
  - GitHub Actions on **Linux** for SwiftPM and editor tests. It is cheap: $0.006/min [V].
  - **Xcode Cloud** for Apple builds, tests and TestFlight uploads. 25 compute hours/month are included with the membership, which is enough for one developer [V].
  - GitHub macOS runners cost $0.062/min [V]. Keep them as a fallback, not the default.
- **Distribution:**
  - **TestFlight** for both Mac and iPhone during the first-user phase.
  - For the public launch, the **Mac App Store plus the iOS App Store as one universal purchase**. This means simple payments and simple updates, and sandboxing is acceptable for a writing app. Folder access for the backup feature uses security-scoped bookmarks [A].
  - A direct notarized download with Sparkle is a later option, only if App Store review or sandbox limits get in the way.
- **Minimum OS: iOS 26, iPadOS 26, macOS 26 (Tahoe), watchOS 26.**
  - iOS 27 and macOS 27 shipped on 2026-09-14 [V].
  - In June 2026, iOS 26 ran on 79% of all iPhones and 86% of iPhones from the last four years [V].
  - A floor of 26 gives the AttributedString `TextEditor` for notes fields, SpeechAnalyzer and the current SwiftUI.
  - Raising the floor to 27 would cut off Intel Macs: macOS 27 is Apple-silicon only [V].
  - Revisit the floor at launch.

---

## 2. Proposed intents

Tiers: **foundation** (the skeleton), **core v1**, **later**, **stretch**. The walking skeleton is F1 to F11, in order. It reaches "the first user can write chapter prose on Mac and iPhone and not lose it".

### F1. Monorepo scaffold and Linux CI (foundation)
**Goal:** create the repo layout from D6 so the Swift package and the editor bundle can both be built and tested on Linux in CI. This gives agents a working base before any Apple tooling is available.
- **In scope:**
  - The `apple/CarrelKit` SwiftPM package with empty `CarrelModel`/`CarrelStore`/`CarrelSync` targets.
  - The `editor/` TypeScript project (pnpm, Vite, Vitest).
  - The `schema/` folder.
  - A GitHub Actions Linux workflow.
- **Out of scope:** the Xcode project, Apple-only targets, the WebKit Playwright run (F4).
- **Acceptance:**
  - `swift test` passes on Linux for CarrelKit.
  - `pnpm test` passes in `editor/`.
  - CI runs both on every PR and is required to pass.
  - The README documents the layout and local commands.
- **Depends on:** nothing.

### F2. Mac access, Apple Developer account, empty app on TestFlight (foundation)
**Goal:** get the build-and-distribute pipe working end to end. An empty SwiftUI multiplatform app (macOS + iOS) is built by Xcode Cloud and installed by the first user through TestFlight on both MacBook and iPhone.
- **In scope:**
  - Developer Program enrolment.
  - The bundle ID and App Store Connect record.
  - The Xcode project linking CarrelKit.
  - An Xcode Cloud workflow on `main` that uploads to TestFlight.
  - Minimum OS 26.
- **Out of scope:** the watch target, App Store submission, CloudKit containers (wait for the sync decision).
- **Acceptance:**
  - The app installs from TestFlight on the user's Mac and iPhone and shows a placeholder screen.
  - Xcode Cloud builds both platforms from `main` without manual steps.
  - The build number is incremented automatically.
  - The process is documented in `apple/README`.
- **Depends on:** F1, and the hardware open question (Q1).

### F3. Document format v1: schema, fixtures, Swift and TS models (foundation)
**Goal:** fix the chapter document format (versioned ProseMirror JSON) so Swift and TypeScript agree on it before any editor or store code exists.
- **In scope:**
  - The ProseMirror schema in TS: nodes paragraph, heading, scene_break, blockquote, hard_break; marks em, strong, underline, strike, link.
  - A JSON Schema plus 10 or more golden fixtures, including a 10k-word chapter.
  - Swift Codable types.
  - Plain text and word count in both languages, with identical results on the fixtures.
- **Out of scope:** comment, suggestion and annotation marks (designed, not built); Markdown export (C6).
- **Acceptance:**
  - Every fixture round-trips byte-stable through Swift decode and encode, and through TS `Node.fromJSON`/`toJSON`.
  - Word counts match between Swift and TS on all fixtures, defined for curly quotes, em-dashes and hyphenation.
  - `schemaVersion` is present, and a migration hook exists that is a no-op for v1.
  - CI fails if the fixtures and the schema diverge.
- **Depends on:** F1.

### F4. Editor bundle v1 and bridge protocol (foundation)
**Goal:** a ProseMirror editor bundle that loads a chapter document, edits it with basic formatting and reports changes over a typed message bridge. It is developed and tested entirely on Linux.
- **In scope:**
  - Bridge messages:
    - `load(doc, settings)`
    - `docChanged` (debounced, with full JSON plus word count)
    - `selectionChanged`
    - `setTheme`
    - `focus`
    - `command(bold…)`
  - Undo and redo through ProseMirror history.
  - Typography CSS with a light and a dark theme.
  - Playwright tests in WebKit.
- **Out of scope:** entity decorations (C3), comments, the native host (F5).
- **Acceptance:**
  - Playwright WebKit test: load the 10k-word fixture, type 500 characters, and the emitted document equals the expected JSON.
  - Typing latency is measured in WebKit and is under 16 ms per keystroke on the 10k-word fixture on CI hardware.
  - The bridge messages are defined in one TS file. A generated or hand-mirrored Swift enum is checked by a fixture test.
  - The bundle is a single self-contained file of 300 KB gzip or less, with no network access.
- **Depends on:** F3.

### F5. Editor host and on-device go/no-go spike (foundation; decision gate)
**Goal:** host the F4 bundle in a WKWebView on macOS and iOS through `CarrelEditorHost`, and test it on real devices against fixed pass/fail criteria. The outcome is either confirming D3 or switching to the TextKit 2 fallback.
- **In scope:**
  - A SwiftUI `ChapterEditor` view wrapping one reused WKWebView.
  - The bundle loaded from app resources through a custom URL scheme.
  - Keyboard avoidance on iOS.
  - A written results checklist added to the intent.
- **Out of scope:** persistence (F6), the app shell.
- **Acceptance:** all of the following must be recorded as pass, or as a documented acceptable issue, on the user's iPhone and Mac:
  - typing in the 10k-word chapter shows no visible lag;
  - autocorrect and the predictive bar work;
  - dictation inserts text correctly;
  - an IME (for example Japanese) composes correctly;
  - VoiceOver can read and edit;
  - copy and paste from Google Docs keeps em and strong and drops the rest;
  - Cmd-Z and shake-to-undo behave.

  The decision (keep the webview, or fall back to TextKit 2) is written into the intent. If it fails, file a TextKit 2 fallback intent with the same document format.
- **Depends on:** F2, F4.

### F6. Local store: GRDB schema, repositories and revisions (foundation)
**Goal:** a local SQLite store for projects, chapters and chapter bodies with crash-safe writes and local revision history, so text is never lost on the device.
- **In scope:**
  - The GRDB schema and migrations.
  - UUIDv7 IDs.
  - Tables: `project`, `chapter` (with an order key), `chapter_body` (JSON, revision, hash) and `chapter_revision` snapshots, with a policy such as every 5 minutes of active editing plus on chapter switch, and pruning.
  - Soft deletes.
  - Repository APIs.
  - Linux tests.
- **Out of scope:** notes and entities (C2, C3), the sync outbox (F10), full-text search (later).
- **Acceptance:**
  - Tests on Linux cover create, rename, reorder and delete-with-restore for projects and chapters.
  - Writing a body is atomic. A simulated crash mid-write leaves the previous revision intact (test with an interrupted transaction).
  - Revision snapshots are created and pruned according to the documented policy.
  - Migrations run from an empty database, and the migration test is in CI.
- **Depends on:** F3.

### F7. App shell: library, chapter list, editor, autosave (foundation)
**Goal:** the first usable app on Mac and iPhone. Pick or create a project, see chapters in a sidebar much like the user's Google Docs tabs, write in the editor, and have every change autosaved.
- **In scope:**
  - `NavigationSplitView` on the Mac, with stacked navigation on iPhone.
  - Add, rename and reorder chapters.
  - Autosave on each debounced `docChanged`, plus on background and quit.
  - A live word count in the toolbar.
- **Out of scope:** notes, entities, sync, export, distraction-free mode.
- **Acceptance:**
  - The user can create a project and three chapters and write text on both Mac and iPhone (separately, before sync).
  - Force-quitting the app within 2 seconds of typing loses at most the last 2 seconds of input.
  - Chapter switching takes under 300 ms on the user's iPhone with a 10k-word chapter.
  - The first user confirms it on TestFlight builds for both platforms.
- **Depends on:** F5, F6.

### F8. Local version history UI (foundation)
**Goal:** let the user see and restore earlier snapshots of a chapter, so mistakes and bad syncs are always recoverable.
- **In scope:**
  - A list of revisions with time and word-count delta.
  - A read-only preview.
  - "Restore as current", which saves the current state as a revision first.
- **Out of scope:** diff views, comparison across devices.
- **Acceptance:**
  - Restoring a revision never discards the current text, because the current text becomes a revision.
  - It works on Mac and iPhone.
  - A test covers restore-then-undo-restore.
- **Depends on:** F6, F7.

### F9. Automatic readable backup export (foundation)
**Goal:** continuously mirror every project as plain Markdown files into a folder the user chooses (iCloud Drive or Files by default). The work then exists outside the app and the backend, which answers the user's file-safety worry from day one.
- **In scope:**
  - Doc JSON to Markdown in `CarrelModel` (Linux-tested).
  - A folder picker with a security-scoped bookmark.
  - Debounced writes.
  - A layout of `Project/01 Chapter title.md`, with notes later.
  - A "last backed up" indicator.
- **Out of scope:** import back from Markdown (C6), DOCX, EPUB.
- **Acceptance:**
  - Editing a chapter updates its `.md` file within 30 seconds.
  - Markdown output matches the golden fixtures.
  - Backups survive app reinstall (the bookmark is restored, or the user is re-prompted).
  - Deleting a chapter in the app moves its file to a `_deleted/` subfolder and never removes it outright.
- **Depends on:** F6, F7.

### F10. Sync outbox and SyncAdapter protocol (foundation)
**Goal:** implement the client half of sync from D5, independent of the backend choice, tested against an in-memory fake server.
- **In scope:**
  - The outbox written in the same transaction as each change.
  - Hybrid logical clock timestamps.
  - Pull and apply.
  - Tombstones.
  - The chapter-body conflict-copy policy.
  - Content-addressed blob hooks.
  - Sync status published to the UI.
- **Out of scope:** the real backend adapter (F11).
- **Acceptance:**
  - Fake-server tests show two clients converging after offline edits to different chapters.
  - Concurrent edits to the same chapter body produce a conflict copy and lose no text.
  - A delete on one client plus an edit on another follows the documented rule.
  - An expired cursor triggers a full resync without duplicates.
- **Depends on:** F6.

### F11. First real sync adapter (foundation)
**Goal:** connect F10 to the backend the sync researcher chose, so the same project is on the user's Mac and iPhone.
- **In scope:**
  - The adapter.
  - Authentication or account handling as the backend needs.
  - A sync status indicator.
- **Out of scope:** sharing and collaboration.
- **Acceptance:**
  - A chapter written on the Mac appears on the iPhone within 1 minute while both are online.
  - Edits made offline on the iPhone sync when it reconnects.
  - A same-chapter conflict shows up as a conflict copy that the user can see.
  - The first user uses it for a week with no lost text, checked against the F9 backups.
- **Depends on:** F10, the sync backend decision.

### Core v1
- **C1. Distraction-free mode (core v1).** A full-screen, chrome-free editor with typewriter scrolling and an optional session word counter. **Acceptance:** one shortcut or tap toggles it; Mac full-screen hides all chrome; iPhone hides the navigation and toolbar; the setting is remembered per device. **Depends on:** F7.
- **C2. Chapter notes and "forward to next chapter" (core v1).** A notes panel per chapter using SwiftUI `TextEditor` with AttributedString, plus an action that moves or copies selected notes to the next chapter. This mirrors the user's Google Docs workflow. **Acceptance:** notes sync, appear in the backup export, and the forward action works on both platforms. **Depends on:** F7. Sync coverage depends on F11.
- **C3. World entities (light) and in-editor highlighting (core v1).**
  - Entities have a name, aliases, one text field and tags.
  - Quick capture: select text and choose "Make entity".
  - The editor gets a decoration plugin: Aho-Corasick matching over the name and alias list, run incrementally on changed ranges.
  - Hover on the Mac or tap on the iPhone opens a native popover with the entity.
  - **Out of scope:** relationships graph, images.
  - **Acceptance:** with 500 entities, highlighting adds under 2 ms per keystroke on the 10k-word fixture; highlights update when entities are renamed; the popover opens within 100 ms; the manuscript JSON contains no highlight data.
  - **Depends on:** F7.
- **C4. Entity autocomplete (core v1).** Typing a name prefix of 2 or more characters offers matching entities. Accepting one inserts the canonical name. **Acceptance:** it can be dismissed with Esc or by continuing to type; it never auto-inserts; it works with the iOS keyboard (it must coexist with the predictive bar per F5's findings). **Depends on:** C3.
- **C5. Word goals and streaks (core v1, client side).** Word-count events are recorded from body deltas. There are daily and project goals, gentle positive feedback, and a goal ring in the toolbar and a widget. **Acceptance:** pasting or deleting large blocks is handled by a documented rule; time zone and day boundaries are tested; no notifications without opt-in. **Depends on:** F7.
- **C6. Export: Markdown, DOCX, EPUB, PDF (core v1).** Export from `CarrelModel` (DOCX and EPUB generated in pure Swift, Linux-tested). PDF comes from the system print path or the webview. **Acceptance:** an exported DOCX opens cleanly in Word and Google Docs with headings and italics kept; the EPUB passes epubcheck; the Markdown matches F9. **Depends on:** F3.
- **C7. EPUB send-to-device (core v1, cheap).** EPUB styled for e-ink, plus share-sheet, Send-to-Kindle email and Boox push helpers with instructions. **Acceptance:** the first user opens a manuscript on their e-reader from one export action. **Depends on:** C6.
- **C8. Idea Inbox (core v1).** Quick capture of text (and later voice) from anywhere: the app, a share extension, an App Intent or widget. Items are filed later to a project, chapter note or entity. **Acceptance:** capture takes under 2 taps from the iPhone home screen; filed items keep their capture date. **Depends on:** F7. Its sync coverage depends on F11.
- **C9. Import from Google Docs (core v1, client parsing).** DOCX import, with Google Docs tabs exported as a DOCX or via the API (coordinate with the import/integration research), mapped to chapters. **Acceptance:** a real multi-tab document from the user imports with chapters split correctly and italics kept. **Depends on:** F3, F6.

### Later
- **L1. Comments (later).** A `comment` mark holding an id, with comment threads in the store and a margin list on the Mac and a sheet on the iPhone. Depends on: F4, F11.
- **L2. Suggestions / track changes (later).** `insertion` and `deletion` marks, a suggest-mode transaction filter, and accept or reject. Depends on: L1.
- **L3. Inline AI annotations (later; only shown when AI is enabled).** An `annotation` mark or anchored decoration that the AI service writes, shown as unobtrusive margin notes. Depends on: L1 and the AI research.
- **L4. Read-only web share link (later).** A static web reader using the same editor bundle in read-only mode, over a scoped token from the backend. It can be limited to chapters and set to expire. Depends on: F11, and backend support (D5 item 8).
- **L5. Real-time collaboration (later).** Each chapter body gets a Yjs document through y-prosemirror. It needs backend relay support. Depends on: L1, the sync backend.
- **L6. Full-text search (later).** SQLite FTS5 over chapters, notes and entities. Depends on: F6.

### Stretch
- **S1. Apple Watch voice capture (stretch).** As in D8. **Acceptance:** recording starts from the complication within 2 taps; the clip arrives in the Inbox with a transcript after the phone receives it; it works when the phone is out of reach and the clip syncs later. Depends on: C8, F2.
- **S2. OPDS feed for e-readers (stretch).** Depends on: C6 and the backend.
- **S3. Android reader app (stretch, probably never).** Kotlin and Readium, only if S2 is not enough.
- **S4. Web editor (stretch).** Only if Windows demand appears (D2).

---

## 3. Open questions for the owner

1. **Mac hardware.** Buy a Mac mini (my default is a base Apple-silicon Mac mini), borrow the partner's MacBook for builds, or rent a cloud Mac at about $109/month? **Default:** buy a Mac mini before F2.
2. **Accepting a web-based editor surface inside the native app.** Are you comfortable with D3, which keeps the native shell and uses ProseMirror for the text, gated by the F5 device test? **Default:** yes, and decide after F5.
3. **Distribution at launch.** Mac App Store plus iOS as one universal purchase, or direct sales on the Mac too? It is a pricing and business question. **Default:** App Store only, with universal purchase.
4. **Android e-reader.** Is "export EPUB and send it to the device" enough for the first user's e-reader? Which device does the user own? **Default:** EPUB plus send-to-device, and no Android app.
5. **Backup folder location.** Is iCloud Drive acceptable as the default location for the readable Markdown backup (a privacy and trust preference)? **Default:** iCloud Drive / Carrel Backups, changeable.
6. **Minimum OS.** iOS and macOS 26 (keeps Intel Macs and older devices) or 27? **Default:** 26.
7. **Licence of the code.** Proprietary or open source? It affects whether GPL or AGPL libraries are an option. **Default:** proprietary, so avoid GPL/AGPL dependencies such as STTextView's GPL build.

---

## 4. Sources

Editor and Apple text APIs:
- WWDC25 session 280, rich text in SwiftUI: https://developer.apple.com/videos/play/wwdc2025/280/
- TextEditor rich text overview: https://www.createwithswift.com/using-rich-text-in-the-texteditor-with-swiftui/
- No attachments in TextEditor (Apple DevRel): https://developer.apple.com/forums/thread/787898
- RTF round-trip and formatting UI issues: https://developer.apple.com/forums/thread/795644
- WWDC26 session 370 (TextKit): https://developer.apple.com/videos/play/wwdc2026/370/
- WWDC26 session 269 notes (no TextEditor changes): https://github.com/ivan-magda/wwdc26-notes/blob/main/sessions/269-what-s-new-swiftui/transcript.md , https://wwdc.ai/2026/269
- TextKit 2, the promised land: https://blog.krzyzanowskim.com/2025/08/14/textkit-2-the-promised-land/ , https://mjtsai.com/blog/2025/08/15/textkit-2-the-promised-land/
- TextKit 2 bugs: https://christiantietze.de/posts/2022/05/psa-textkit-2-has-bugs , https://developer.apple.com/forums/thread/795657 , https://developer.apple.com/forums/thread/764442 , https://charleswiltgen.github.io/Axiom/reference/textkit-ref
- STTextView: https://github.com/krzyzanowskim/STTextView ; Runestone: https://github.com/simonbs/Runestone ; RichTextKit: https://github.com/danielsaidi/RichTextKit ; lexical-ios: https://swiftpackageindex.com/facebook/lexical-ios
- Tiptap: https://tiptap.dev , https://tiptap.dev/pro-license , https://tiptap.dev/blog/release-notes/were-open-sourcing-more-of-tiptap
- ProseMirror-in-WKWebView examples: https://github.com/stevengharris/MarkupEditor , https://github.com/djam90/notez
- Wikimedia moving from a webview editor to native: https://phabricator.wikimedia.org/T344282
- WebKit text-input bugs: https://bugs.webkit.org/show_bug.cgi?id=265674 , https://developer.apple.com/forums/thread/800476
- CRDTs: https://github.com/yjs/y-prosemirror , https://automerge.org/blog/rich-text/ , https://loro.dev/blog/v1.0 , https://github.com/loro-dev/loro-prosemirror , https://github.com/loro-dev/loro-swift , https://github.com/y-crdt/yswift/releases , https://github.com/automerge/automerge-swift

Persistence:
- SwiftData in OS 27: https://mjtsai.com/blog/2026/06/23/swiftdata-in-appleos-27/ , https://developer.apple.com/videos/play/wwdc2026/274/
- SwiftData custom DataStore threads: https://developer.apple.com/forums/thread/786276 , https://developer.apple.com/forums/thread/769717
- GRDB: https://forums.swift.org/t/grdb-7-is-out/77465 , https://forums.swift.org/t/grdb-v7-10-0-android-linux-windows-and-sqlcipher-swiftpm/84754
- SQLiteData: https://forums.swift.org/t/sqlitedata-1-0-an-alternative-to-swiftdata-with-cloudkit-sync-and-sharing/82211 , https://github.com/pointfreeco/sqlite-data/releases
- CKSyncEngine issues: https://developer.apple.com/forums/thread/771941 , https://developer.apple.com/forums/thread/775531
- Ulysses iCloud limits: https://ulysses.app/answers/icloud

Competitors:
- Scrivener: https://www.literatureandlatte.com/store/scrivener , https://scrivener.tenderapp.com/help/kb/ios/dropbox-syncing-with-ios , https://forum.literatureandlatte.com/tag/sync
- Ulysses: https://reedsy.com/studio/resources/ulysses-writing-app-review , https://www.vice.com/en/article/ulysses-writing-app/
- iA Writer: https://ia.net/pricing
- Bear: https://bear.app/faq/features-and-price-of-bear-pro/
- Novelcrafter: https://novelcrafter.com/pricing , https://feedback.novelcrafter.com/bug-reports/p/lost-content-when-switching-between-two-devices
- Dabble: https://reedsy.com/studio/resources/dabble-writing-review
- LivingWriter: https://kindlepreneur.com/living-writer-review/ , https://nl.trustpilot.com/review/livingwriter.com
- Ellipsus: https://help.ellipsus.com/article/is-ellipsus-free
- Atticus: https://reedsy.com/studio/resources/atticus-review/
- Plottr: https://docs.plottr.com/article/30-what-are-plottrs-software-requirements
- Obsidian: https://obsidian.md/pricing
- Campfire: https://campfirewriting.com/apps
- Reedsy Studio: https://reedsy.com/studio/resources/book-writing-software-faq , https://reedsy.com/studio/resources/reedsy-studio-vs-atticus-vs-scrivener
- Mac vs Windows among writers: https://johnaugust.com/?p=79

Android, e-ink and e-readers:
- Boox Android versions: https://9to5google.com/2026/09/15/boox-announced-android-16-tablets/ , https://www.techradar.com/tablets/ereaders/onyx-boox-go-7-review , https://www.androidcentral.com/tablets/onyx-boox-note-air-5-c-review
- Kobo Dropbox: https://help.kobo.com/hc/en-us/articles/360033830114
- Send to Kindle EPUB: https://blog.the-ebook-reader.com/2022/11/17/new-send-to-kindle-webpage-can-send-epubs-and-documents-to-kindles/
- Readium Kotlin: https://readium.org/kotlin-toolkit/3.2.0/guides/getting-started/
- Swift SDK for Android: https://swift.org/blog/swift-6.3-released/ , https://www.swift.org/blog/exploring-the-swift-sdk-for-android/
- Skip: https://skip.tools/blog/skip-is-free

Watch, CI and OS:
- SpeechAnalyzer: https://developer.apple.com/videos/play/wwdc2025/277/
- WatchConnectivity: https://developer.apple.com/documentation/watchconnectivity
- OS 27 requirements: https://tidbits.com/2026/07/20/the-real-system-requirements-for-%ef%a3%bfos-27/ , https://9to5mac.com/2026/05/18/macos-27-will-drop-support-for-these-four-mac-models/
- iOS 27 release date: https://macrumors.com/2026/09/09/apple-announces-ios-27-release-date/
- iOS adoption: https://developer.apple.com/support/app-store/
- Apple Developer Program: https://developer.apple.com/support/enrollment/
- Xcode Cloud: https://developer.apple.com/xcode-cloud/get-started/
- GitHub Actions pricing: https://docs.github.com/en/billing/reference/actions-runner-pricing
- Codemagic: https://docs.codemagic.io/billing/pricing/
- Cloud Macs: https://www.scaleway.com/en/mac-mini-m2/


---

# Verification addendum (2026-12-03)

A second pass re-checked the claims this report left unverified. Where a row below corrects the text above, the row wins.


Checked 2026-12-03. Sources are primary where possible: GitHub repos read through the GitHub API and shallow clones, npm registry, Apple docs and WebKit Bugzilla. "arch" means `docs/architecture.md`.

## Claims

| # | Claim as stated (location) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 1 | arch, "Known unverified facts": "whether automerge-swift builds on Linux". client D4: "The Swift bindings are experimental [V]". | **CORRECTED** | **It does not build on Linux, and the block is deliberate.** `Sources/Automerge/_AutomergeLinux.swift` contains `#if os(Linux) #error("This explicit error is to indicate that this package doesn't support Linux as it stands")`. On Apple platforms the Rust core ships as a prebuilt XCFramework. Upstream CI runs on macOS plus a WASI/wasm job; there is no Linux job. Issue #201 "Linux Support" has been open since 2024-11. Latest release is 0.7.2 (2025-12-20). The last commit was 2026-10-09, with 30 open issues and PRs. It is maintained but slow, and pre-1.0. | https://github.com/automerge/automerge-swift/blob/main/Sources/Automerge/_AutomergeLinux.swift ; https://github.com/automerge/automerge-swift/issues/201 ; https://github.com/automerge/automerge-swift/releases | **arch "Repo layout" ("All but UI and WebView host test on Linux") and "Where the CRDT runs" are affected; intents 001, 004, 007 and 029 change.** Any CarrelKit target that imports Automerge (the store and `ChapterReader`, intent 007) cannot run `swift test` on Linux. Isolate automerge-swift in its own target (e.g. `CarrelCRDT`), keep CarrelModel and the GRDB parts free of it, and test that target on a macOS GitHub runner, which is free for this public repo (row 19). Intent 029 should take its stated fallback: the TS/Node ChapterDoc serializer on Linux. Intent 004 can mark this question answered. |
| 2 | arch "Known unverified facts": automerge-swift "its rich-text API". intent 006 note: "the CRDT then moves to Swift (automerge-swift splice and marks)". | **CORRECTED** (partly) | **Marks and cursors are public; blocks and spans are not.** Public: `mark(obj:start:end:expand:name:value:)` with `ExpandMark` `.before/.after/.both/.none`, plus `marks`, `marksAt(position:heads:)`, `cursor(obj:position:[heads:])`, `position(obj:cursor:)`, `spliceText` and `updateText`. Not public: `splitBlock`/`joinBlock` exist only in the internal UniFFI layer (the `Document` wrapper never exposes them), and there is no `spans()`. PR #249 "Expose rich text blocks and spans to Swift" is open (2026-10-07). Open issue #214: mark-at-position returns Null after a mark was removed. | https://github.com/automerge/automerge-swift/pull/249 ; https://github.com/automerge/automerge-swift/issues/156 ; `Sources/Automerge/Document.swift`, `Marks.swift` | **Intent 004 (and 007's `ChapterReader`).** A Swift reader of `@automerge/prosemirror` documents must parse paragraphs and headings, which are block markers. On 0.7.2 it can only do that by walking the raw block-marker map objects inside the text sequence by hand, or by running from the PR #249 branch or a fork. Add to 004's scope: "ChapterReader reads block markers; record whether it needs PR #249 or a fork." The intent 006 fallback (TextKit plus CRDT in Swift) needs `splitBlock` too, so its note should read "splice, marks and blocks (needs PR #249)". |
| 3 | arch "Known unverified facts": "path binding in `@automerge/prosemirror`; mark expansion". | **CONFIRMED**, with caveats | Version **0.2.0** (npm latest, 2026-02-25; no commits since). The README says: *"This plugin is beta quality software. The API will probably change a bit before a stable release and there are bugs."* **Path binding:** `init(handle, ["text"], {schemaAdapter})`. The path is an array into the Automerge doc, so several fields per document is possible in principle (untested here). The "handle" is a small interface (`docSync()`/`doc()`, `change()`, `on/off("change")`), so automerge-repo is not required. **Mark expansion:** it is taken from ProseMirror's `inclusive`. `inclusive: true` gives `"both"` and anything else gives `"none"`, so `before`/`after` cannot be expressed (open issue #3). Peer dependency: `@automerge/automerge ^3.1`; current Automerge JS is 3.5.0, with 3.6.0-alpha on 2026-12-01. | https://github.com/automerge/automerge-prosemirror (README, `src/index.ts`, `src/pmToAm.ts`, `src/types.ts`) ; https://www.npmjs.com/package/@automerge/prosemirror | **Intent 004:** an `origin` mark defined with `inclusive: false` maps to `expand: "none"`, which fits intent 008's rule that newly typed characters are unmarked. Record this as the design. |
| 4 | Known limitations of `@automerge/prosemirror` (caller's item 2; not stated in the report) | **NEW FINDING** | Open issues that touch our schema: **#25 "Adding `<hr>` breaks loading"** (a leaf block crashes `init` with "Match cannot be null"; open PR #49 "Block embed fix"); **#41 "Merged content can violate the schema"**; **#42 "Adjacent nodes of the same type get merged in transit"**; **#44 "Deletion across blocks is incompletely mirrored on connected peers"**; **#59 `within` mappings drop attrParsers**; **#29 marks lost on copy/paste with leading or trailing spaces**. 24 issues and PRs are open in total. | https://github.com/automerge/automerge-prosemirror/issues | **Intents 003 and 004.** `scene_break` is a leaf block like `<hr>`, so map it as an `isEmbed` block and add a fixture with a scene break between two paragraphs. Add merge tests for adjacent same-type blocks, cross-block deletes, and two blockquotes in a row. A schema violation after a merge must be repaired, not crash the editor. |
| 5 | client D3: "Loro-prosemirror is a younger alternative [V]"; "loro-swift and yswift are experimental or stale [V]" | **CONFIRMED**, with nuance | `loro-prosemirror` is at **v0.4.4** (2026-08-22), with 17 issues and PRs open. It supports cursors via EphemeralStore, undo, and several editors on one doc by container ID. `loro-swift` is at **1.19.1** (2026-11-24) and very actively released, but its README still says "experimental Swift bindings". It is Apple-only (XCFramework; CI on macOS) and exposes rich text: `mark`, `getRichtextValue`, `applyDelta`, `getCursor`. `yswift` is stale: last push 2024-07, release 0.2.1 from 2024-04. `y-prosemirror` is 1.3.7 and active. | https://github.com/loro-dev/loro-swift ; https://github.com/loro-dev/loro-prosemirror ; https://github.com/y-crdt/yswift | **Intent 004:** Loro is a credible second candidate on the JS side, and its Swift side is better maintained than automerge-swift. It has the same no-Linux limit. |
| 6 | intent 004 note: "Do not use automerge-repo, which is dormant." (arch "Sync" says "automerge-repo-swift is dormant") | **CORRECTED** (intent wording only) | **automerge-repo-swift is dormant** (last push 2024-11-01), so the arch row is right. **JS automerge-repo is active**: v3.0.0-beta.0 shipped 2026-11-27. | https://github.com/automerge/automerge-repo/releases ; https://github.com/automerge/automerge-repo-swift | **Intent 004 note:** change it to "automerge-repo-swift is dormant; JS automerge-repo is not needed because the binding takes a minimal handle". No decision change. |
| 7 | arch "Known unverified facts": "Automerge WASM memory and load time in WKWebView on iPhone" | **STILL UNVERIFIED** (no Automerge-in-WKWebView measurements exist), with risk evidence | Measured locally: `@automerge/automerge` 3.5.0 ships a **3.6 MB `.wasm` (1.1 MB gzip)**. Evidence of risk: automerge #705 (open) reports iOS Safari `load()` peaking at about 500 MiB for a 670 KiB doc (Automerge 2.x, 2023). #1738 (open, 2026-11-23): loaded docs retain a value-column-sized buffer per edit. #1443 (closed 2026-07): wasm heap corruption in save/merge, seen in iOS WKWebView. On the WebKit side: wasm memory on iOS is bounded by jetsam rather than a fixed cap, with about 300–500 MB reliably available after reloads (bug 269777, a duplicate of megabug 269937). Bug 304810 (open, Safari 26): high memory in the wasm compilation thread, where jetsam killed the process on iOS 26.6.2 in 4 of 4 runs. | https://github.com/automerge/automerge/issues/705 ; https://github.com/automerge/automerge/issues/1738 ; https://github.com/automerge/automerge/issues/1443 ; https://bugs.webkit.org/show_bug.cgi?id=269777 ; https://bugs.webkit.org/show_bug.cgi?id=304810 | **Intent 006 acceptance:** add peak WebContent memory for load, a 30-minute editing session and a reload, on the oldest target iPhone. Also add "WebContent process termination is recovered without data loss", using the WKWebView termination callback plus a reload from the Swift store. **Intent 004:** measure memory after load plus 1,000 edits (bug #1738). |
| 8 | arch "Known unverified facts": "disabling Writing Tools in WKWebView"; intent 005 "Writing Tools off by default"; intent 042 "Apple Writing Tools stays off" | **CONFIRMED**, with a new caveat | `WKWebViewConfiguration.writingToolsBehavior` exists (iOS 18 / macOS 15; WebKit bug 280645 fixed its availability). It is set **per configuration**, so it applies to the whole web view. The HTML `writingsuggestions` attribute only controls inline predictions, not Writing Tools. **New:** on iOS 27.2 a "Siri AI" item appears in the text-selection edit menu of WKWebView and UITextView even with `writingToolsBehavior = .none`. It sends the selection to Siri, and no API removes it (forum thread with no answer). | https://bugs.webkit.org/show_bug.cgi?id=280645 ; https://developer.apple.com/forums/thread/855173 ; https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/writingsuggestions | **Intent 042:** "Allow Writing Tools" must recreate the web view, or use a second configuration, because the setting cannot be flipped live. The acceptance "UI test … finds no AI string except the single Settings row" will fail on iOS 27 because of the system Siri menu item. Reword it to "no Carrel AI surface", and say plainly that system Siri is outside Carrel's control. **Intent 005:** set `writingsuggestions="false"` too, if inline predictions should stay off. |
| 9 | intent 008 note: "dictation through the system keyboard counts as typed, because the WebView cannot reliably tell it apart [unverified]"; arch: "whether keyboard dictation is distinguishable from typing" | **CONFIRMED** (it cannot be told apart reliably) | Input Events has no dictation `inputType`. On iOS, WebKit dictation fires `beforeinput`/`input` (usually `insertText`) **without** composition events (bug 261764, open since 2023, no WebKit reply). The only signal is a heuristic: multi-word inserts with no composition. Separately, WebKit has mislabelled spell-check replacements as `insertText` instead of `insertReplacementText`. | https://bugs.webkit.org/show_bug.cgi?id=261764 ; https://www.w3.org/TR/input-events-2/ ; https://bugs.webkit.org/show_bug.cgi?id=217695 | None: intent 008's scoping stands. Drop "[unverified]". Whether a Writing Tools rewrite (when allowed) arrives as `insertReplacementText` is still unknown, so intent 008's `system.writingTools` origin needs a device test in intent 006. |
| 10 | client D3: "Dictation, IME, VoiceOver, keyboard avoidance and undo integration are unverified [A]." | **STILL UNVERIFIED** (device-only), with known issues found | **IME:** known Safari/iOS issues with ProseMirror. `isComposing` can drift on iOS; iOS commits a composition when the selection changes (WebKit 164369); compositions get stuck when content changes mid-composition (WebKit 255857). **VoiceOver:** Safari does not announce deletions in JS-managed contenteditable (WebKit 279214, open; it names Lexical, not ProseMirror). **Dictation:** see row 9. | https://discuss.prosemirror.net/t/iscomposing-gets-out-of-sync-on-ios/4067 ; https://bugs.webkit.org/show_bug.cgi?id=164369 ; https://bugs.webkit.org/show_bug.cgi?id=255857 ; https://bugs.webkit.org/show_bug.cgi?id=279214 | **Intent 005:** "a remote change applied while typing keeps the caret" should also say "and does not break an in-progress IME composition". Queue remote changes and decorations until `compositionend`. **Intent 006:** add "VoiceOver announces deletions" to the checklist. |
| 11 | client D3: "WKWebView text input on iOS has a history of bugs … Wikimedia moved its iOS editor from a webview to native" (caller: shipping apps using web editors in a native shell; Bear, Craft and Day One could not be confirmed) | **CORRECTED / expanded** | **Bear:** native. Its "Panda" editor, now spun out as Lettera (2026), is Swift + AppKit + **TextKit 1 ("never 2!")** per a developer on it. **Craft:** native (Catalyst; editor reportedly UITextView-based, from secondary sources). **Day One:** native custom editor; a web view is used only for HTML-embed code blocks. **Notion:** started as a web-view wrapper; Apple's developer story (2026-10-28) says the editor is the last part being moved to native, for performance. **Obsidian mobile:** Capacitor web app with CodeMirror 6 (forum statements), with iOS reload/memory and 30 fps complaints. **MarkEdit (Mac):** CodeMirror in WKWebView. iA Writer and Ulysses were not checked (believed native). | https://christiantietze.de/portfolio/lettera/ ; https://developer.apple.com/news/?id=tejokjnx ; https://forum.obsidian.md/t/what-technology-obsidian-mobile-is-developed-with/40125/3 ; https://dayoneapp.com/guides/release-notes/ios-release-notes/ ; https://github.com/MarkEdit-app/MarkEdit/wiki/Why-MarkEdit | No decision change, but the precedent is weak. None of the leading Apple-native prose apps uses a web editor, and the most prominent web-editor-in-shell app (Notion) is leaving it. Keep the intent 006 gate strict, and record this in arch's Editor row as the known risk. |
| 12 | client D3: "WWDC26 added no `TextEditor` APIs. Apple points people who need more control to `UITextView`/`NSTextView` [V]" | **CONFIRMED** | The WWDC26 session 269 transcript and digest contain no TextEditor mention. Session 370 says TextEditor is "the most convenient way" for long-form text in SwiftUI, then shows a `ViewRepresentable` for more control. Session 370 also confirms the new `NSTextViewportRenderingSurface` and the viewport-layout delegate conformance. | https://github.com/ivan-magda/wwdc26-notes (sessions 269, 370) ; https://developer.apple.com/videos/play/wwdc2026/370/ | None. |
| 13 | client D3: "TextKit 2 has a documented history of long-document scrolling and height bugs" | **CONFIRMED** (as history; nothing OS 27-specific found) | Forum reports from 2024–2025: wrong document height, slow `ensureLayout`, degradation above about 3,000 lines, and TextKit 1 fallback triggers on macOS 26. In 2026 Lettera, the Bear team's editor, chose TextKit 1. Nothing found showing that the OS 27 changes fix these issues. | https://developer.apple.com/forums/thread/795657 ; https://developer.apple.com/forums/thread/761364 ; https://christiantietze.de/portfolio/lettera/ | None. The intent 006 fallback should consider TextKit 1 as well as TextKit 2. |
| 14 | client D3: "lexical-ios. Pre-release, and its last activity was around April 2025 [V]" | **CORRECTED** | The repo moved to `meta/lexical-ios`. Commits continue to 2026-11-25, mostly lint and migration work synced from Meta. The README still says "pre-release with no guarantee of support"; the last tagged release is 0.2.0 (2023). | https://github.com/meta/lexical-ios | None (still rejected). |
| 15 | client D3: "STTextView. GPL-3.0 or a commercial licence [V]"; "RichTextKit"; "Runestone" | **CONFIRMED** | STTextView's README: GPL v3.0 or commercial licence. Runestone (MIT) was active as of 2026-11-30. | https://github.com/krzyzanowskim/STTextView | None. |
| 16 | client D9: "Xcode Cloud … 25 compute hours/month are included with the membership" | **CONFIRMED** | 25 h/month are included. Paid tiers: 100 h $49.99, 250 h $99.99, 1,000 h $399.99, 10,000 h $3,999.99 per month. | https://developer.apple.com/xcode-cloud/ | None. |
| 17 | client D9: "Apple Developer Program: $99/year" | **CONFIRMED** | $99 per membership year; fee waivers exist only for nonprofits, education and government. | https://developer.apple.com/programs/whats-included/ | None. |
| 18 | client D9: "In June 2026, iOS 26 ran on 79% of all iPhones and 86% of iPhones from the last four years [V]" | **CONFIRMED** | Measured 2026-06-07: iPhone 79% / 86%; iPad 68% / 79%. Apple's page shows no iOS 27 figures yet. | https://developer.apple.com/support/app-store/ | None. |
| 19 | client D9: "GitHub Actions on Linux … $0.006/min"; "GitHub macOS runners cost $0.062/min. Keep them as a fallback, not the default." (also intent 002 note) | **CORRECTED** (cost implication) | The prices are right, but **standard GitHub-hosted runners, macOS included, are free for public repositories**, and this repo is public (`gh repo view`: PUBLIC; intent 001 says so too). | https://docs.github.com/en/billing/reference/actions-runner-pricing ; https://docs.github.com/en/billing/concepts/product-billing/github-actions | **Intents 001, 002 and 004, and the arch "Build/release" row.** A macOS runner job costs nothing while the repo stays public. Use it for the automerge-swift target (row 1) and for `xcodebuild` compile checks before the Mac arrives. Xcode Cloud remains the path for signing and TestFlight. Note: if the repo goes private, macOS costs $0.062/min. |
| 20 | client D9: "Raising the floor to 27 would cut off Intel Macs: macOS 27 is Apple-silicon only [V]"; D8: "watchOS 27 dropped Series 6, 7, 8, Ultra 1 and SE 2 [V]" | **CONFIRMED** | macOS 27 runs only on Apple silicon; it dropped the Mac Pro 2019, MBP 16" 2019, MBP 13" 2020 4-port and iMac 27" 2020. iOS 27 drops no iPhones (iPhone 11 is still the oldest). The watchOS 27 drops are as stated. | https://tidbits.com/2026/07/20/the-real-system-requirements-for-%ef%a3%bfos-27/ | None. |
| 21 | client D2: "Being Apple-only is the most common criticism of Ulysses."; "The gap writers complain about is *Windows*, not *a browser* specifically [V, with weak evidence]" | **CONFIRMED** (with nuance) | Reviews (TechRadar, Kindlepreneur, Reedsy 2026-05) name Apple-only and subscription-only as the two main drawbacks. TechRadar also flags "no web-based version", so the browser gap is mentioned too, though less often. "Most common" is a tie with the subscription complaint. Reddit sentiment was not checked. | https://www.techradar.com/reviews/ulysses ; https://reedsy.com/studio/resources/ulysses-writing-app-review ; https://kindlepreneur.com/ulysses-review/ | None. Optionally soften to "one of the two most common criticisms". |
| 22 | client D8: "SpeechAnalyzer, which is iOS 26+ and **not available on watchOS** [V]. Check its device and locale requirements [A]." (intent 037 "SpeechAnalyzer's device and locale requirements are unverified"; intent 068 "SpeechTranscriber does not run on watchOS") | **CONFIRMED** (watchOS) / **CORRECTED** (device and locale) | Availability metadata: SpeechAnalyzer and SpeechTranscriber are on iOS, iPadOS, Mac Catalyst, macOS, tvOS and visionOS 26+, **with no watchOS**. **Apple publishes no device list.** DTS says to check `SpeechTranscriber.isAvailable` at runtime. Locales come from `supportedLocales` (downloadable) and `installedLocales`, and assets are installed through `AssetInventory`. The documented fallback is **`DictationTranscriber`**, "compatible with older devices", which uses the system-dictation models with on-device locales only. The Simulator is unsupported. One developer reports `isAvailable == false` on an iPhone 11 Pro (anecdotal). | https://developer.apple.com/documentation/speech/speechtranscriber ; https://developer.apple.com/documentation/speech/dictationtranscriber ; https://developer.apple.com/forums/thread/802863 ; https://developer.apple.com/forums/thread/806765 | **Intent 037:** replace "unverified" with "runtime `isAvailable`/`supportedLocale(equivalentTo:)`, then DictationTranscriber, then save audio only". Testing needs a physical device. |
| 23 | intent 037 scope: "World names passed as contextual strings" (from ai/product; relevant to this API) | **STILL UNVERIFIED** for SpeechTranscriber | Apple's docs describe `AnalysisContext.contextualStrings` and custom vocabulary (`SFSpeechLanguageModel`) **only on DictationTranscriber's page**. SpeechTranscriber's page does not mention biasing. | https://developer.apple.com/documentation/speech/dictationtranscriber | **Intent 037:** the "name transcribes correctly 4 of 5" target may need DictationTranscriber with contextual strings or a custom language model. The intent should test both transcribers. |
| 24 | client D8: "An App Intent ('Record idea'), so Siri and the Ultra's Action button can start a recording [A]." (intent 068) | **CORRECTED** | Direct third-party Action-button bindings on watchOS are limited to workout and dive intents (`StartWorkoutIntent`, `StartDiveIntent`, …). The Action button can, however, run a **Shortcut**, so an App Shortcut that wraps "Record idea" is the supported path. A watchOS 26.5 Action-button regression is also reported. | https://developer.apple.com/documentation/appintents/actionbuttonarticle ; https://support.apple.com/en-qa/guide/watch/apda005904ef/watchos ; https://developer.apple.com/forums/thread/826465 | **Intent 068:** reword to "Action button via a Shortcut that runs the Record idea App Shortcut". Test that it launches into recording within 2 presses. |
| 25 | client D7: "A later option is an OPDS feed … which KOReader and Moon+ Reader can subscribe to on Boox [A]." | **CONFIRMED** | KOReader has full OPDS support, including search. Moon+ Reader supports OPDS catalogs without OpenSearch. Both run on Boox (Android). | https://komga.org/docs/guides/opds ; https://standardebooks.org/help/how-to-add-an-opds-feed-to-your-ereader | None. |
| 26 | client D3: "Each document is a 3-10k-word chapter, which is a small size for ProseMirror [A, to be measured in F5]" | **STILL UNVERIFIED** | No public benchmark found. The extra cost is the Automerge binding and the WASM (row 7), not ProseMirror itself. | none | Already covered by intents 004 and 006. |
| 27 | client D3: "No native TextKit editor has a mature CRDT binding [A]" | **STILL UNVERIFIED** | None was found incidentally. Only the raw bindings exist (automerge-swift, loro-swift). Not searched specifically. | none | None. |
| 28 | client D7: "Kobo and Kindle cannot run apps at all [A]"; D9: "Folder access for the backup feature uses security-scoped bookmarks [A]"; D1, D3, D6 opinions (Kotlin Multiplatform, agents know ProseMirror, Tuist) | **STILL UNVERIFIED** (not searched; low impact or opinion) | Not checked, to save budget. | none | None. |

Tally by row: **CONFIRMED 13** (rows 3, 5, 8, 9, 12, 13, 15, 16, 17, 18, 20, 21, 25). **CORRECTED 8** (rows 1, 2, 6, 11, 14, 19, 22, 24; row 22's watchOS half is confirmed). **STILL UNVERIFIED 6** (rows 7, 10, 23, 26, 27, 28; row 28 was not searched). Row 4 is a **new finding** the report did not make.

## Decisions at risk

1. **"Shared Swift code tests on Linux" for anything that touches Automerge (arch Repo layout and CRDT rows; intents 001, 004, 007, 029).** automerge-swift deliberately refuses to compile on Linux, and loro-swift is Apple-only too. **Change:** add a `CarrelCRDT` target that only `CarrelStore` (or a separate store adapter) depends on, and keep `CarrelModel` CRDT-free. Add a free macOS GitHub runner job to intent 001's CI (the repo is public), and make intent 007's Linux tests cover the GRDB layer with a fake document codec. Intent 029 uses the Node serializer. Intent 004 records the "builds on Linux" question as answered: no.
2. **The Swift `ChapterReader` assumes automerge-swift can read rich text (intents 004, 007, 006 fallback).** Block markers and spans are not in the released Swift API (PR #249 is open). **Change:** intent 004 must prove the reader on 0.7.2, using raw block-marker objects, or on PR #249 or a fork, and record which. The intent 006 fallback note should say it needs block support too.
3. **`@automerge/prosemirror` is beta (0.2.0, quiet since February 2026), with open schema and merge bugs; leaf blocks like `<hr>` crash loading (intents 003 and 004).** **Change:** add scene-break, adjacent-block and cross-block-delete merge fixtures to intent 004's acceptance, and add "a schema-invalid merge is repaired, not fatal". Keep Loro (active, 0.4.4) as the second candidate.
4. **Writing Tools and the AI opt-in promise (intent 042).** The web view's Writing Tools switch is per configuration, and on iOS 27.2 a system Siri AI menu item appears regardless of it. **Change:** intent 042's "no AI string" acceptance should exclude system menus, the toggle must rebuild the web view, and the policy copy should mention system AI features Carrel cannot hide.
5. **iPhone memory headroom for Automerge WASM in WKWebView (intent 006).** There is no data, and there are real jetsam and wasm memory reports. **Change:** add peak-memory and WebContent-crash-recovery criteria to intent 006, and post-edit memory growth to intent 004.
6. **Small wording or scope fixes:** intent 002 and arch Build/release ("GitHub macOS runners as fallback only": they are free here); intent 037 (DictationTranscriber fallback, and contextual strings possibly DictationTranscriber-only); intent 068 (Action button goes through a Shortcut); intent 004 note (JS automerge-repo is active, not dormant); intent 005 (IME-safe remote apply).

## Search budget

WebSearch calls used: **19 of 35**. Everything else came from WebFetch, the GitHub REST API, npm registry queries and shallow clones, none of which count against the budget.
