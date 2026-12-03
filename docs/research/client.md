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
