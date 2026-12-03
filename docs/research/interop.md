> Research input, written 2026-12-03 by one of five independent researchers. Where it disagrees with `docs/architecture.md` or with an intent, those win. Its own proposed-intent IDs are cited from intents as `interop <ID>`.

# Carrel Writer: import, export, publishing formats and integrations

Research date: 2026-12-03. Scope: Google Docs import, imports from other tools, exports, round-tripping with editors, AO3, other integrations.

## How to read this

- **[V]** means verified this session, with the source given. **[A]** means assumed, from prior knowledge. **[A]** claims are plausible, but check them before building on them.
- **Caveat about verification.** Partway through, the session's shared web-search budget ran out. A few store and help pages also returned HTTP 403, 429 or 503 (Amazon, Shunn, AO3 itself).
  - I therefore verified the most decision-critical facts by reading primary sources directly. For AO3 that meant AO3's own source code on GitHub, whose `en.yml` contains the actual Terms of Service strings. For Google it meant Google's REST reference and release notes.
  - Store-format details for Kobo, Apple Books, IngramSpark and Send to Kindle, and the formats of minor tools, are mostly **[A]**. None of the decisions below depend on them in a way that a later check could flip.
- Ownership boundary: the document model belongs to the editor researcher. Section 2 lists what this area **needs** from it.

---

## 1. Decisions

### D1. Google Docs import v1: an in-app "Import from Google Docs" flow that uses Google's native Picker (`drive.file` scope only) and the Docs API `documents.get`. It runs entirely on-device, needs no backend and needs no restricted scopes. A dropped-in `.docx`/`.md` file is the offline fallback.

**Reasoning**
- Every tab, with its nesting, is returned by `documents.get` with `includeTabsContent=true`. Each tab has `tabId`, `title`, `parentTabId`, `index`, `nestingLevel`, `iconEmoji` and recursive `childTabs` [V tabs how-to; REST reference]. Each tab carries its own body, footnotes, lists, inline images and `commentAnchors` [V].
- Since **30 Sep 2026 (GA)**, the Docs API also returns comment threads. Each comment has an anchor range carrying a `tabId`, plus replies and an OPEN/RESOLVED status (`commentsViewMode=COMMENTS_VIEW_MODE_INCLUDED`, which needs `suggestionsViewMode=SUGGESTIONS_INLINE`) [V Docs release notes; documents.get reference]. This removes the old problem that Drive API comment anchors were opaque for Docs [V Drive comments guide].
- `documents.get` accepts `drive.file` [V documents.get "Authorization scopes"]. `drive.file` is non-sensitive [V Docs auth page], so we avoid sensitive and restricted scopes, CASA security assessments and the 100-user unverified-app cap.
- Google documents a **desktop and mobile Picker flow**:
  - The app opens the OAuth URL in the system browser with `trigger_onepick=true&prompt=consent`, and the redirect returns `picked_file_ids` plus an auth code [V desktop/mobile Picker guide].
  - Only `drive.file` is allowed in this flow, and it cannot be combined with other scopes [V]. That suits us.
  - On iOS/macOS we use `ASWebAuthenticationSession` [A: the guide doesn't mention iOS/macOS; spike it].
- This is better than export:
  - Export of a multi-tab doc defaults to the current tab in the UI ("All tabs" must be chosen) [V Docs help 15499791].
  - API `files.export` has no documented per-tab option and flattens tabs [A: community reports only].
  - Tab boundaries are therefore unreliable in exported files, and they are exactly the structure the first user depends on.

**Mapping (default; shown in an import preview where the user can change it)**
- Top-level tab becomes a chapter, in tab order. The title comes from the tab title.
- Child tab becomes, by default, a note attached to its parent chapter. The user's "notes attached to each chapter" most likely live in child tabs or in comments, so we must ask (see open question Q1). Per tab, the user can switch this to "scene", "chapter", "note" or "skip".
- Headings inside a tab are kept as headings. An option offers "Split chapters into scenes at Heading 2 / at `***`/`#` lines".
- Comments become anchored comments: open ones are active and resolved ones are imported as resolved. Replies, authors' display names and timestamps are kept.
- Suggestions:
  - If the document model supports pending suggestions, they are imported as pending suggestions.
  - Otherwise the user chooses "accept all" or "reject all" at import (`suggestionsViewMode` gives both previews) [V suggestions how-to].
- Footnotes map to footnotes [V present per tab].
- Images are downloaded immediately, because `contentUri` lives about 30 minutes [V]. They are stored as project assets.
- The tab's `iconEmoji` is kept as chapter metadata (cheap, and it signals that nothing was lost).
- Equations, person chips and rich links (Drive/YouTube) become plain text or links [V: the equation content is not exposed].

**Later path:** "Refresh from Google Docs" (one-way re-import that matches chapters by `tabId`; see D2 and intent L3) for the transition period when the author still writes in Docs.

**Rejected alternatives**
- Google Takeout: it is bulk, slow and per-account, it gives no reliable tab structure [A] and it is the wrong UX for one novel. It is mentioned only in help text as a backup source.
- A backend-proxied OAuth flow: a server storing Google user data drags in CASA if scopes are restricted, and it is pointless for a one-shot import.
- `documents.readonly` or `drive.readonly`: these are sensitive or restricted [V], so they need verification work and scare users on the consent screen.

**What would change my mind**
- A spike shows `commentsViewMode` is rejected under `drive.file`. In that case, ship comments via the `.docx` fallback (Google's downloads include comments [V Docs help 9759608; this is stated for Takeout and downloads]) and file a follow-up for the API.
- The Picker browser flow turns out to be unworkable on iOS. In that case, keep v1 as "export All tabs as .docx and import", with tab detection by Heading/page-break heuristics.

### D2. No two-way sync with Google Docs. This confirms the owner's suspicion.

**Reasoning**
- Docs writes go through `batchUpdate`, which is index-based (UTF-16, per segment). It needs revision guards, and every request must name a `tabId` [V best-practices].
- There is no push without an HTTPS webhook server, and watch channels expire within 1 day to 1 week [V push guide]. Both sides would need a three-way merge between incompatible formatting models.
- That is weeks of fragile work, and it would anchor the product to Google's model just when we want the author to move in.
- A one-way **refresh** import (D1, later) covers the realistic need ("I wrote chapter 12 in Docs on my work laptop").
- Exporting `.docx` covers "I need to send it to someone who uses Docs", because Google Docs opens `.docx` [A, well known].

**Rejected:** continuous sync, and write-back of comments or suggestions to Docs (the latter is now technically possible via the Sept-2026 API, but has no user value).

**Change my mind if:** a meaningful share of target users co-write live with Google Docs collaborators and refuse to move them.

### D3. Import set v1 is Google Docs (API), Word `.docx`, Markdown (file, folder or Obsidian vault), plain text, RTF and our own project archive. After that come Scrivener, then EPUB/AO3 downloads, then the rest via their `.docx`/Markdown exports.

**Reasoning (demand × effort)**

| Rank | Source | Format open? | Structure we can keep | Parser | Tier |
|---|---|---|---|---|---|
| 1 | Google Docs | API documented [V] | Tabs → chapters, child tabs, comments, suggestions, footnotes, images | Own Swift over REST | v1 |
| 2 | Word .docx (also covers the exports of Dabble, Novelcrafter, LivingWriter, Atticus, Ulysses, Pages and Vellum users' sources) | ECMA-376, open | Headings → chapters/scenes, comments, footnotes, images, styles (italics etc.) | Own Swift: ZIPFoundation (MIT) + `XMLParser`. Apple's `NSAttributedString` `.officeOpenXML` is **macOS-only** [V Apple docs JSON] and drops comments/structure [A] | v1 |
| 3 | Markdown / Obsidian vault | CommonMark/GFM, open | Folder = part, file = chapter, front-matter → metadata/tags, `[[wikilinks]]` → entity links | swift-markdown (Apache-2.0, on cmark-gfm) [V] | v1 |
| 4 | Plain text / RTF | Open | "Chapter N"/`#`/`***` heuristics, italics (RTF) | Foundation (`NSAttributedString` RTF, iOS+macOS [A]) | v1 (cheap) |
| 5 | Scrivener 3 `.scriv` | Undocumented but plain: `.scrivx` XML binder + `Files/Data/<UUID>/content.rtf`, `synopsis.txt`, `notes.rtf` [A] | Binder hierarchy → parts/chapters/scenes, synopses, document notes, labels/status/keywords → tags, Research folder → notes/assets, Characters/Places folders → world entries (heuristic) | Own Swift (XML + RTF via Foundation). No Swift library exists. scrivsidian (TS, MIT) is a reference [V] | later (first after v1) |
| 6 | EPUB (incl. AO3 downloads) | Open (W3C) | Spine/nav → chapters, AO3 preface/notes/endnotes/tags | Own Swift (zip + XHTML). Readium Swift toolkit is BSD-3 [V] but is a reader, so it is overkill | later |
| 7 | AO3 HTML download | AO3 template, readable in source [V] | `#preface` (title, `dl.tags`, summary, notes), per-chapter `h2.heading` + `.userstuff` + `#endnotesN`, `#afterword` | Own Swift HTML parsing (e.g. SwiftSoup, MIT [A]) | later (with EPUB) |
| 8 | Ulysses | Library is proprietary [A]. Exports Markdown/TextBundle/DOCX [A] | Via Markdown/TextBundle export: groups → folders | Covered by the Markdown importer + TextBundle (open spec [V textbundle.org]) | later (small) |
| 9 | yWriter `.yw7` | XML, readable [A] | Chapters/scenes, characters, locations, items | PyWriter (MIT, archived May 2026) as a reference [V] | later |
| 10 | Plottr `.pltr` | JSON [A] | Beats/cards, characters, places | Own | later |
| — | Novelcrafter, Dabble, LivingWriter, Atticus | Closed. Dabble exports DOCX/Markdown/Google Docs, with "Include notes" appending notes after each section [V Dabble docs]. Others export DOCX/MD [A] | Manuscript only. Codex/world data comes via Markdown if the tool exports it | Generic .docx/.md importers + a short "coming from X" help page | v1 via generic importers |
| — | Campfire, World Anvil | Closed or partial exports [A] | World entries only | Not planned | not planned |
| — | Final Draft `.fdx`, Fountain | Open (Fountain) [A] | Screenplay | Not relevant to prose novelists | not planned |

- The `.docx` path does the most work: almost every closed tool exports it, so one good importer plus chapter heuristics covers the long tail.
- Scrivener is the most valuable structured format among serious novelists [A], so it comes first after v1.
- Plain text and RTF are nearly free.

**Change my mind if:** early users beyond the first come mostly from one closed tool with a structured export (e.g. Novelcrafter's codex). In that case, a dedicated importer for it moves up.

### D4. Every importer produces one intermediate `ImportedProject` tree. A shared preview-and-mapping screen and a single committer write it into the document model. There are no per-format UIs.

**Reasoning**
- It keeps each importer small (parse only).
- The user gets one consistent "here's what we found: 32 chapters, 41 notes, 118 comments, 6 images; change mapping" screen, and the importer pieces become independently testable with fixture files.
- Chapter detection heuristics for flat sources apply in order:
  1. Heading 1/Title style.
  2. Page break followed by short line.
  3. A regex line such as `Chapter \d+|Chapter [A-Z][a-z]+|Prologue|Epilogue|Part …`.
  4. Scene breaks from `***`, `#` or a centred glyph line, which map to scene boundaries or a scene-break node.

  These are also what Vellum relies on (Heading 1) [V Vellum help].

**Rejected:** importing straight into the model per format, which duplicates the mapping logic and gives no preview.

### D5. Exports v1 are: open project archive, `.docx` (two presets), EPUB 3, Markdown (single file and folder-per-chapter), plain text, PDF (reading and manuscript, not print-ready), and HTML (single file, plus AO3-ready per-chapter copy). Later: print-ready PDF with trim sizes, RTF, ODT and the Word round-trip import.

**Reasoning (who needs what)**
- **Agents, editors, beta readers in Word.** They need `.docx` in standard manuscript format, built with **real Word styles**: Normal (12 pt Times New Roman, double-spaced, 0.5" first-line indent), Heading 1 for chapter titles, a "Scene Break" paragraph style showing `#`, page break before each chapter, a header with surname / short title / page number, and a title page with word count [A Shunn rules; the page was 403 this session].
  - Real styles matter because Vellum detects chapters by Heading 1 [V]. KDP, Draft2Digital and Atticus also take `.docx` (D2D: ".doc or .docx", also RTF/TXT/ODT [V D2D FAQ]; Atticus [A]).
  - One `.docx` generator with two presets ("Manuscript (Shunn)" and "Standard / Vellum-ready") therefore serves agents, editors, ProWritingAid/Grammarly users (who just open the file) and every formatting tool.
- **Ebook stores and readers.** They need EPUB 3.
  - KDP accepts EPUB, DOCX, KPF and others; MOBI is no longer accepted for fixed-layout since March 2025 [V KDP G200634390]. D2D accepts EPUB for ebooks [V]. Kobo, Apple Books and IngramSpark accept EPUB 3 [A].
  - Output must pass **EPUBCheck** and carry EPUB Accessibility 1.1 metadata (`schema:accessMode`, `accessibilityFeature`, `accessibilityHazard`, `accessibilitySummary`, `dcterms:conformsTo`) [V W3C epub-a11y-11]. This is cheap to emit for reflowable prose and future-proofs against European Accessibility Act checks at retailers [A on enforcement detail].
  - No Kindle-specific format: Send to Kindle and KDP take EPUB [A for Send to Kindle; Amazon help returned 503].
- **Self-publishing print.** Print-ready PDF is a **later** item. It needs trim sizes (6×9 most common; 5×8 and 5.5×8.5), gutter by page count (0.375" for 24–150 pages up to 0.875" for 701–828), outside margins ≥0.25", fully embedded fonts and no bleed for text-only books [V KDP G201834180, GVBQ3CMEQW3W2VL6, G201834260].
  - Most self-publishers use Vellum or Atticus for print, and those take our `.docx`, so we don't need to compete in v1.
- **Reading PDF.** Simple paginated PDF for beta readers and for printing at home: v1.
- **Markdown.** Single file plus folder-per-chapter with YAML front matter: v1. This is the owner's explicit ask and the best "no lock-in" signal.
- **AO3/HTML.** Covered in D10.
- **RTF.** Later and cheap: Foundation can write it from attributed strings. **ODT:** later, low demand. **Fountain:** not planned.

**Change my mind if:** the first user self-publishes paperbacks without Vellum or Atticus. Then print PDF moves to v1.

### D6. Exports use one small compile model: Export sheet → preset → a handful of options. There is no Scrivener-style compile-format editor.

Options (all presets share them):
- Which chapters to include (a per-chapter "include in export" flag, default on, plus a checkbox list in the sheet).
- Front matter: an auto-generated title page, plus optional user-written front/back-matter documents (dedication, acknowledgements, about the author) flagged as front or back matter.
- Chapter heading style: "Chapter One", "Chapter 1", Title only, or Number + Title.
- Scene-break style: `#`, `* * *`, a centred ornament, or a blank line.
- Whether to include notes and comments.
- Metadata: title, author or pen name, language, and the cover image for EPUB.

Built-in presets:
- Manuscript submission (.docx Shunn)
- Beta-reader copy (PDF + EPUB)
- Vellum/Atticus hand-off (.docx standard)
- Ebook (EPUB)
- Markdown backup (folder)
- Plain text
- AO3 chapter (HTML)

Users can save a modified preset per project.

**Reasoning:** Scrivener's compile power is famously confusing [A]. This covers 95% of real hand-offs and matches the "lightweight" brief.

**Rejected:** a user-defined style templating language, and per-format CSS editors. Revisit only on demand.

### D7. All conversion runs on-device in Swift with a small dependency set. No pandoc.

**Reasoning**
- Pandoc is GPL-2 [V COPYING.md]. Bundling it in a closed app is distribution under the GPL [A: get legal advice if it's ever considered], and it does not run on iOS anyway.
- Server-side pandoc would break the privacy and offline preference and add a service to run.
- The formats we need are all ZIP + XML/XHTML or text, and we control both ends of our exports.

**Dependencies**
- ZIPFoundation (MIT) [A], for `.docx`, EPUB and archive.
- Foundation `XMLParser`/`XMLDocument` (the latter macOS-only, so prefer a streaming `XMLParser` model on both platforms [A]).
- swift-markdown (Apache-2.0) [V].
- SwiftSoup (MIT) [A], for HTML import.
- Foundation `NSAttributedString` for RTF.
- PDF: render our own HTML+CSS through `UIPrintPageRenderer`/`UIMarkupTextPrintFormatter` (iOS) and `NSPrintOperation`/WKWebView printing (macOS) [A; spike first]. A TextKit-based layout is the fallback for the print-ready tier.
- Apple's `.officeOpenXML` is macOS-only [V], so it is not used. We write OOXML ourselves, which is also how we get real styles.

**Change my mind if:** a format arrives that we must read but can't parse reasonably (e.g. `.doc` binary, `.pages`). Then add an optional server-side converter for that one format, with explicit user consent.

### D8. Word round-trip (export `.docx` → editor tracks changes and comments in Word → re-import as a reviewable pass) is feasible. It is a **later** item that depends on in-app suggestions and comments existing in the model.

**Reasoning**
- Tracked changes are plain OOXML: `w:ins`/`w:del` with author and date, `comments.xml`, and `commentsExtended.xml` for replies and resolved state [A for element details]. Pandoc proves they can be read (`--track-changes=all` yields insertions, deletions and comments with author and time [V pandoc manual]).
- Because **we** produced the file, we can embed stable anchors and map changes back reliably. Use bookmarks per chapter (`w:bookmarkStart w:name="carrel-ch-<id>"`), plus per-paragraph ids or a content-hash alignment as a fallback.
- The re-import becomes in-app suggestions and comments attributed to the editor ("Review pass from Jane, 3 Dec"). The author then accepts or rejects them in Carrel.
- Edits outside tracked changes (an editor who turned tracking off) are handled by a paragraph-level diff against the exported snapshot, shown as suggestions.
- This only works once the model has suggestions, so it comes after the core collaboration work.

**Rejected:** a full Word clone, and generic "import any edited docx and merge". Without our anchors, the latter is only a diff, but that diff path is the fallback anyway.

### D9. "Editing integrated into the platform": build it in this order, which is a recommendation to the collaboration and editor owners.

1. **Comments everywhere** (imports already bring them in).
2. **Snapshots and compare** (revision passes: "Draft 2 → Draft 3" diff).
3. **Suggest mode (track changes) in-app**, with collaborator roles view / comment / suggest / edit. An invited human editor works in Carrel itself.
4. **Word round-trip** (D8) for editors who will only use Word. The majority of professional freelance editors work in Word with Track Changes [A].
5. **Grammar** via an on-device checker (Harper, Apache-2.0, Rust, offline [V]) behind a setting, rather than ProWritingAid or Grammarly.
   - The Grammarly third-party SDK was discontinued in 2024 [A].
   - LanguageTool's free public API forbids automated requests and caps at 20 KB per request [V]. Its paid API sends text to Germany [V]. Self-hosting means Java on a server [V].
   - Interop with ProWritingAid/Grammarly users therefore means **".docx out, round-trip in"**, not an API integration.
   - Grammar ownership may sit with the AI/editor researcher; this is input only.

### D10. AO3: no automated integration, neither read nor write. Verdict: infeasible to do legitimately, as the owner suspected. Build an "AO3 posting helper" plus an AO3-download importer instead.

**Verified facts**
- **There is no public API.**
  - AO3's codebase has an `/api/v2` that only supports `works#create`, `works#search`, `bookmarks#create` and `bookmarks#search`.
  - It is gated by admin-issued API tokens and requires an `archivist` user. It exists for Open Doors bulk imports [V otwarchive `config/routes.rb`, `app/controllers/api/v2/base_controller.rb`].
  - No chapter-update or user-facing endpoint exists.
- **Terms of Service** (effective 19 Nov 2024 [V en.yml]). Users agree not to use AO3:
  - "to interfere with or disrupt AO3, any OTW-hosted Content, or any services, sites, servers, or networks connected to OTW sites"
  - "to conduct any commercial activity … including … scraping Content in order to commercialize it" [V en.yml `what_you_cant_do`].
  - A commercial app automating AO3 is squarely exposed to both clauses.
- **Rate limits and fragility.**
  - Rack::Attack defaults are 300 requests per 300 s and 5 logins per 20 s [V config.yml]. Production may differ.
  - ao3downloader's README (22 Nov 2026) calls itself "minimally functional" after AO3 emergency maintenance, and warns of per-user rate limiting and Cloudflare blocks of IPs and VPNs [V].
  - FanFicFare notes several sites becoming hard to support "often due to CloudFlare" [V].
  - I found no tool that posts chapters to AO3 [unverified: search budget].
- **AO3's own "Import from URL"** works for any logged-in user for their own works: up to 25 works, or 200 chapter URLs into one work [V works_controller + config.yml].
  - Admins can switch it off (`importing_enabled`) [V].
  - It parses `.chapter-content` or `<body>` and `Title:`/`Summary:` lines from generic pages [V story_parser.rb].
  - It only creates **new** works, so it is useless for "push chapter updates".
- **Downloads:** formats are `azw3, epub, mobi, pdf, html` [V config.yml]. The HTML has a stable structure:
  - `#preface` holds `h1` title, `.byline`, `dl.tags`, and summary/notes in `blockquote.userstuff`.
  - Chapters use `h2.heading`, then `.userstuff`, then `#endnotesN`.
  - `#afterword` closes the file [V app/views/downloads].
- **Limits:** chapter content max 500,000 characters displayed (510,000 hard), summary 1,250, notes and endnotes 5,000 each, title 255 [V config.yml].
- **Allowed HTML:**

  ```
  a abbr acronym address b big blockquote br caption center cite code col colgroup details figcaption figure dd del dfn div dl dt em h1–h6 hr i img ins kbd li ol p pre q rp rt ruby s samp small span strike strong sub summary sup table tbody td tfoot th thead tr tt u ul var
  ```

  - Global attributes are `align dir lang title`, plus `class` (for work skins). There is no inline `style`.
  - `img src` must be http/https [V sanitizer_config.rb].

**What we build (the most that is legitimate)**
- **Import:** the user's own AO3 HTML or EPUB downloads become a project. Preface becomes work metadata (title, summary, tags as tags, notes). Chapters become chapters, with per-chapter notes and endnotes attached as notes.
- **AO3 chapter export:** clean HTML in the allowed subset only (`p`, `em`, `strong`, `hr` or a centred `p` for scene breaks, `blockquote`, `sup`/`sub`, `s`, `u`). It provides:
  - Separate copy buttons for title, summary, beginning notes, end notes and body, with live character counters against the limits above.
  - "Copy as rich text" for AO3's Rich Text mode and "Copy HTML" for HTML mode.
- **Deep links:** the user pastes their work URL once. We open `https://archiveofourown.org/works/<id>/chapters/new` (and `/works/new` for a new work) in the browser. These routes exist [V routes.rb]; login is the user's own.
- **Posting tracker:** per chapter, "Posted to AO3 on <date>" is marked manually after pasting. We keep a content hash so the chapter shows **"changed since posted"**.
- **Not built:**
  - Any login, scraping, form-submission or bookmarklet that posts on the user's behalf.
  - Download-by-URL from AO3 inside the app. It would be a scraper, subject to Cloudflare and rate limits, and close to the commercial-scraping clause. The user downloads from AO3 themselves (one tap in a browser), and AO3 offers download only where the creator allows it, which is the case for their own works [A].
  - Hosting a page for AO3's Import-from-URL. It is technically viable for a *first* post of a finished multi-chapter work, but it is new-works-only, can be disabled, and needs us to serve the text publicly. Not worth it.

**Change my mind if:** OTW publishes a user-facing API, or a posting-by-email feature appears. I saw no sign of either [V only for "no API in code"].

### D11. Other integrations: lean on the system, and build no cloud SDKs.

- **Dropbox, Google Drive, OneDrive, iCloud Drive as import sources and export destinations.** These are covered by the Files app and document picker (`fileImporter`/`fileExporter`, `UIDocumentPickerViewController`, `NSOpenPanel`/`NSSavePanel`) through File Provider extensions [A: standard Apple behaviour]. No Dropbox or Google SDK is needed, so the "a dropbox" ambiguity costs nothing here.
- **Automatic backup export.** A scheduled export of the open archive to a user-chosen folder, using a security-scoped bookmark.
  - It is reliable on macOS (any provider) and for iCloud Drive on iOS. Third-party providers on iOS may not stay writable in the background [A].
  - It complements, not replaces, the managed backup decided by the storage researcher. Its job is the "I can see my files" reassurance the first user wants.
- **Share sheet:** export any preset straight to Mail, Messages, the Kindle app or Books. **App Intents/Shortcuts:** "Export project as …", "Add idea to inbox" (the inbox belongs to the capture owner) and "Get word count".
- **Send to Kindle and e-ink readers.**
  - EPUB export plus the share sheet (Kindle app or Send-to-Kindle email) covers Kindle [A: Amazon pages 503'd; EPUB has been the Send-to-Kindle format since 2022].
  - Boox and other Android e-ink readers open EPUB natively; Boox's reader and KOReader do [A].
  - **The "Android read-only app" stretch goal is satisfied by EPUB export plus sideloading, so drop the Android app.**
  - A cheap later upgrade: the backend serves a private **OPDS** feed per user (an open Atom catalog that KOReader, Moon+ and Boox readers consume [A]), so the device pulls the latest EPUB without a cable.
- **Wattpad:** no public API, and its ToS bars automated crawling [V policies.wattpad.com/terms], so copy-paste only.
- **Royal Road, FanFiction.net, Scribble Hub, Tapas:** no known posting APIs [A]. FFN and Scribble Hub sit behind Cloudflare in practice [V FanFicFare wiki]. AO3 also refuses FFN imports [V story_parser.rb]. Copy HTML or rich text only.
- **Substack:** no public posting API [A]. Copy rich text only.
- **Kindle Vella:** discontinued in February 2025 [V Wikipedia citing a KDP announcement]. Nothing to do.
- All of these are served by the "Copy chapter as rich text / HTML" feature built for AO3 (intent C9). No dedicated intents.

---

## 2. What this area needs from the internal document model (requirements for the editor researcher)

These are things that must be representable losslessly, or import and export will lose data.

1. **Hierarchy.** Project → optional Part → Chapter → optional Scene. Every node has a stable id, a title, an order, an "include in export" flag and a front-matter / body / back-matter role. Nesting depth must be at least 3, so that Google child tabs and Scrivener folders survive.
2. **Notes attached to any node.** Several per node, ordered, each a rich-text document. These are the user's chapter notes and their "forward to next chapter" workflow.
3. **World entries.** Characters, places, items and so on, each a title plus a rich body plus tags. Text spans can link to entries; this is the target for Obsidian wikilinks and Scrivener character folders.
4. **Inline marks.** Italic, bold, underline, strikethrough, superscript/subscript, links, small caps (optional).
5. **Block types.** Paragraph; heading levels 1–3 (inside a chapter); block quote; ordered and unordered list; horizontal rule; an explicit **scene-break node** (rendered per export preset, not stored as `***` text); a page break (optional); an image with alt text; a footnote reference with footnote content; a centred/alignment attribute on a paragraph (needed for epigraphs and AO3/Word round-trip); a "poem/verse" or preformatted block.
6. **Comments.** Anchored to a text range that survives edits. They need threads with replies, author (which may be an external, non-user name such as "Editor (Word)" or a Google display name), timestamps and resolved state.
7. **Suggestions (tracked changes).** Insertion, deletion and (ideally) formatting change, with author and timestamp, accept/reject, and grouping into a named **review pass**. This is required for D8 and for importing Google suggestions as pending.
8. **Assets.** Images and a cover stored per project, referenced by id.
9. **Metadata.**
   - Project: title, subtitle, author or pen name, language, series, cover, and AO3 work URL (optional).
   - Chapter: tags/labels, status, synopsis, emoji or icon, and source ids (`googleTabId`, `scrivenerUUID`, `ao3ChapterId`) so refresh re-imports can match.
   - Per-chapter "posted to AO3" state plus a content hash.
10. **Deterministic serialisation.** There must be a lossless mapping to the open archive (intent F3). If the model can't round-trip through the archive, the "no lock-in" promise is false.
11. **Word count** per node, computed one way and used identically by goals and by manuscript-format export.

---

## 3. Proposed intents

Tiers: **foundation** (others depend on it), **core v1**, **later**, **stretch**.

### F1. Import pipeline, intermediate tree and preview screen (foundation)

**Goal:** One `ImportedProject` intermediate tree (nodes, notes, comments, suggestions, entities, assets, metadata, source ids), a mapping/preview screen and a committer into the document model. Every importer only has to parse into the tree.

**In scope**
- Tree types.
- Shared heuristics: chapter detection from headings, page breaks or "Chapter N" lines, and scene-break detection.
- Preview showing counts and the per-node role (chapter/scene/note/skip), editable.
- Commit into a **new** project.
- An import report listing what was dropped.

**Out of scope**
- Any specific format.
- Merging into an existing project (the refresh case is L3).

**Acceptance criteria**
- [ ] A fixture tree with parts, chapters, scenes, notes, comments and images commits into a project with identical structure and counts. This is covered by a unit test.
- [ ] Heuristics split a flat text with "Chapter One…Chapter Three", `***` breaks and a "Prologue" into 4 chapters with the right scene breaks.
- [ ] The preview lets the user change a node's role, and the change is reflected after commit.
- [ ] Unsupported elements appear in an import report ("3 equations converted to text").

**Depends on:** the document model (editor researcher's area).

### F2. Export engine and presets (foundation)

**Goal:** A compile step that walks the document model with options (included chapters, front/back matter, heading style, scene-break style, notes on or off, metadata) and feeds a format writer. It also provides an Export sheet with built-in and per-project saved presets.

**In scope**
- The option model.
- A normalised "export tree" handed to writers.
- The Export sheet UI on macOS and iOS.
- Saving presets per project.
- Share sheet and Save to Files destinations.

**Out of scope**
- The individual format writers (C5–C9).
- Templating or custom CSS.

**Acceptance criteria**
- [ ] Excluding chapter 3 removes it from every format.
- [ ] Changing the scene-break style changes the output in every format without changing the manuscript.
- [ ] Front-matter documents appear before chapter 1 and back-matter documents after the last chapter.
- [ ] A saved preset survives app restart and syncs with the project.
- [ ] Export runs offline on iOS and macOS.

**Depends on:** the document model.

### F3. Open project archive: format spec, export and restore (foundation / core v1)

**Goal:** A documented, zipped, human-readable project archive (`.carrel` = zip). It holds `project.json` (manifest, hierarchy, metadata, presets), one Markdown file per chapter, scene and note, entries as Markdown with YAML front matter, `comments.json` and `suggestions.json` with anchors, and `assets/`. It can be exported and re-imported losslessly. This is the "leave any time" guarantee, and it is also a backup format.

**In scope**
- A written spec, `FORMAT.md`, shipped inside every archive.
- A versioned schema.
- Export.
- Import/restore into a new project.
- A round-trip test.

**Out of scope**
- Incremental or scheduled backup (C10).
- Cloud storage.

**Acceptance criteria**
- [ ] Export → import yields a project equal to the original: structure, text, marks, notes, entries, comments, suggestions, assets and metadata. This is checked by an automated round-trip test on a rich fixture.
- [ ] Unzipped, the chapters are readable in any Markdown editor in the right order (numeric filename prefixes).
- [ ] `FORMAT.md` in the archive describes every file and field.
- [ ] Archives from schema version N import into version N+1 (a migration test exists once v2 does).

**Depends on:** F1 (restore uses the import commit) and F2 (the archive is an export preset).

Precedents: novelWriter and Manuskript use plain-text project folders [A], and TextBundle [V].

### C1. Google Docs import via native Picker and Docs API (core v1)

**Goal:** "Import from Google Docs" opens Google's Picker in the system browser (`drive.file`, `trigger_onepick=true`). It fetches the picked doc with `documents.get` (`includeTabsContent`, `SUGGESTIONS_INLINE`, `COMMENTS_VIEW_MODE_INCLUDED`), maps it into the F1 tree as in D1, and discards the token afterwards.

**In scope**
- Google Cloud project and OAuth client per platform.
- Picker flow via `ASWebAuthenticationSession`.
- Mapping of tabs and child tabs, headings, lists, footnotes, comments with replies and resolved state, suggestions, and images (downloaded immediately).
- Brand verification for the consent screen.

**Out of scope**
- Refresh/re-import (L3).
- Write-back.
- Restricted scopes.
- Takeout.

**Acceptance criteria**
- [ ] A test doc with 5 top-level tabs, child tabs, comments (one resolved, one with replies), one suggestion, a footnote and an image imports with chapters in tab order. Child tabs become notes under the right chapter, all comments are anchored to the right text, and the image is present.
- [ ] Only the `drive.file` scope is requested. The consent screen shows no "unverified app" warning in production.
- [ ] No Google data or token passes through our backend.
- [ ] A spike note records whether comments work under `drive.file`. If not, the comments fallback (via C2's docx) is documented and used.

**Depends on:** F1, the document model (comments and suggestions).

### C2. Word .docx import (core v1)

**Goal:** Parse `.docx` (ZIPFoundation + `XMLParser`) into the F1 tree: paragraphs and runs with marks, Heading styles, page breaks, lists, block quotes, footnotes, comments (with `commentsExtended` replies and resolved state where present), images, and tracked changes imported as accept-all or pending.

**In scope**
- This is the Google "Download → .docx (All tabs)" fallback.
- It also takes exports from Dabble, Novelcrafter, Atticus, LivingWriter, Ulysses and Scrivener.
- A "Coming from X" help page per tool.

**Out of scope**
- `.doc` binary.
- `.pages`.
- Round-trip review passes (L4).

**Acceptance criteria**
- [ ] A Word file using Heading 1 per chapter imports with the correct chapter count. A file without headings falls back to the "Chapter N" and page-break heuristics.
- [ ] Italics, bold, footnotes and images survive.
- [ ] Comments come in anchored, with author names.
- [ ] A Google Docs "All tabs" `.docx` export of the C1 fixture imports with the right chapters (or the known loss is documented in the import report).
- [ ] It works on iOS. It must not use `NSAttributedString.officeOpenXML`, which is macOS-only.

**Depends on:** F1.

### C3. Markdown, Obsidian, plain text and RTF import (core v1)

**Goal:** Import a single `.md`/`.txt`/`.rtf` file, or a folder or Obsidian vault of Markdown files, into the F1 tree.

**In scope**
- Folder → part/chapter by filename order.
- YAML front matter → metadata and tags.
- `[[wikilinks]]` to files in a chosen "world" folder → entries and links.
- TextBundle (`.textbundle`/`.textpack`) for Ulysses and Bear users.

**Out of scope**
- Obsidian plugins' custom syntax (dataview, callouts beyond block quotes).

**Acceptance criteria**
- [ ] A vault with `Manuscript/01 Chapter.md…` and `Characters/*.md` imports chapters in order and characters as world entries, with wikilinks resolved.
- [ ] A plain-text novel with "CHAPTER 1" lines splits correctly.
- [ ] RTF italics survive.
- [ ] A TextBundle with an image imports the image.

**Depends on:** F1.

### C4. .docx export: Manuscript (Shunn) and Standard presets (core v1)

**Goal:** Our own OOXML writer producing Word files with real named styles:
- Normal
- Heading 1 for chapter titles
- Scene Break
- Title, Author, Front Matter
- Block Quote
- Footnotes, comments (optional) and images

There are two presets. **Manuscript** is 12 pt TNR/Courier, double-spaced, 1" margins, a surname/title/page header, chapters starting on a new page lowered about 1/3, `#` scene breaks, and a title page with rounded word count. **Standard** is Vellum/Atticus-ready.

**In scope**
- Each chapter wrapped in a `carrel-ch-<id>` bookmark, so L4 can map back.
- Optional export of comments as Word comments.

**Out of scope**
- Tracked-changes export.
- Custom templates.

**Acceptance criteria**
- [ ] The file opens without repair prompts in Word (Mac), Pages, LibreOffice and Google Docs.
- [ ] In Word's Navigation pane every chapter appears as a Heading 1.
- [ ] Importing into Vellum (or Atticus) detects all chapters with no manual split. This is a manual check on a fixture.
- [ ] The manuscript preset matches a Shunn-format checklist, which lives in the intent.
- [ ] Re-importing via C2 yields the same structure.

**Depends on:** F2.

### C5. EPUB 3 export (core v1)

**Goal:** Reflowable EPUB 3 with a nav document, a spine per chapter, cover, title page and front/back matter, embedded images, a simple stylesheet, scene-break rendering per preset, and EPUB Accessibility 1.1 metadata. It must pass EPUBCheck.

**In scope**
- The `mimetype` entry first and stored uncompressed.
- Language and metadata.
- Optional embedded fonts off by default.

**Out of scope**
- Fixed layout.
- KPF/AZW3/MOBI.
- DRM.

**Acceptance criteria**
- [ ] EPUBCheck (current version) reports 0 errors on the fixture, run in CI or a dev script.
- [ ] It opens and navigates by chapter in Apple Books, the Kindle app via Send to Kindle, and a Boox/KOReader device. This is a manual check for each.
- [ ] Accessibility metadata is present (`accessMode`, `accessibilityFeature`, `accessibilityHazard`, `accessibilitySummary`, `conformsTo`).
- [ ] Excluded chapters are absent, and the TOC matches the chapters.

**Depends on:** F2.

### C6. Markdown and plain-text export (core v1)

**Goal:** Two outputs. Single-file Markdown (or `.txt`), and a folder-per-project zip with one `NN-chapter-title.md` per chapter plus YAML front matter (title, status, tags) and an optional `notes/` folder.

**Out of scope**
- Comments and suggestions (those live in the F3 archive).

**Acceptance criteria**
- [ ] The output renders correctly in a CommonMark viewer, with italics, footnotes (GFM syntax) and scene breaks as `* * *`.
- [ ] The folder export re-imports through C3 with the same chapter order.
- [ ] Plain-text export contains no Markdown syntax.

**Depends on:** F2.

### C7. Reading and manuscript PDF export (core v1)

**Goal:** Paginated PDFs for beta readers and home printing. There are two presets: Manuscript (US Letter/A4, Shunn-like) and Reading (A5-like, book typography). Both render from export HTML+CSS through the platform print renderers.

**Out of scope**
- Trim sizes and gutters for KDP (L5).

**Acceptance criteria**
- [ ] The output is a multi-page PDF with page numbers, chapters starting on new pages, and working PDF outline bookmarks per chapter.
- [ ] It works offline on iOS and macOS.
- [ ] It handles a 120k-word fixture in under about 30 s on a recent iPhone [the target is an assumption; adjust after the spike].

**Depends on:** F2.

### C8. Automatic backup export to a folder (core v1)

**Goal:** Optionally write the F3 archive to a user-chosen folder (iCloud Drive, Dropbox or anything in Files) on a schedule and after N minutes of edits. It keeps the last K versions, so the author can always see their work as plain files.

**Out of scope**
- The managed server backup, which belongs to the storage researcher.

**Acceptance criteria**
- [ ] After enabling it on macOS with a Dropbox folder, an archive appears and updates after edits.
- [ ] On iOS it works with iCloud Drive. The behaviour of third-party providers is documented.
- [ ] Old versions are pruned to K.
- [ ] A failure surfaces a visible, non-nagging warning.

**Depends on:** F3.

### C9. HTML export and "AO3 / web serial posting helper" (core v1 for HTML; the helper is "later" unless the first user posts to AO3; see Q3)

**Goal:**
- A single-file HTML export.
- A per-chapter "Copy for posting" panel that emits HTML restricted to AO3's allowed subset, plus rich-text copy. It has separate copy buttons and character counters for title, summary (1,250), notes and end notes (5,000) and body (500,000).
- An "Open AO3" link to `/works/<id>/chapters/new` or `/works/new`.
- Per-chapter "Mark as posted" with a "changed since posted" badge.

**Out of scope**
- Any automated AO3 access: login, scraping, posting, downloading.
- Platform-specific helpers for Wattpad, Royal Road or Substack (the rich-text copy covers them).

**Acceptance criteria**
- [ ] The generated HTML contains only tags and attributes from AO3's allowlist, with no inline `style`. A unit test checks this against the list in D10.
- [ ] Pasting into AO3's HTML mode preview keeps italics, scene breaks and paragraphs. This is a manual check, done by the user on their own account.
- [ ] Counters warn at the limits.
- [ ] Editing a posted chapter shows "changed since posted".

**Depends on:** F2, and project/chapter metadata fields.

### L1. Scrivener 3 project import (later; first after v1)

**Goal:** Read a `.scriv` package: `.scrivx` binder XML, then the Draft folder hierarchy as parts, chapters and scenes. `content.rtf` becomes text, `synopsis.txt` becomes the synopsis, `notes.rtf` becomes notes, labels/status/keywords become tags, Research becomes notes and assets, and folders named like Characters or Places become world entries (confirmed in the preview).

**Out of scope**
- Scrivener 2 / Windows 1 formats (detect and ask the user to upgrade or export .docx).
- Compile settings.
- Snapshots (optional stretch).

**Acceptance criteria**
- [ ] The Scrivener "Novel" template sample project imports with binder order intact.
- [ ] Synopses and document notes are attached to the right nodes.
- [ ] Italics in RTF survive.
- [ ] A package picked from the Files app on iOS imports. Package and folder access must be handled.

**Depends on:** F1, C3 (RTF).

### L2. EPUB and AO3-download import (later)

**Goal:** Import EPUB (spine plus nav) generically. Detect AO3 HTML/EPUB downloads (`#preface`, `dl.tags`, `h2.heading`, `#endnotesN`, `#afterword`) and map them to work metadata, tags, chapters, and chapter notes and end notes.

**Acceptance criteria**
- [ ] A user-downloaded AO3 HTML file of a multi-chapter work imports with chapter titles, beginning notes and end notes as chapter notes, and summary and tags as project metadata.
- [ ] The same work as EPUB gives the same result.
- [ ] A non-AO3 EPUB imports chapters from the nav.
- [ ] Nothing in the app fetches from archiveofourown.org.

**Depends on:** F1.

### L3. Refresh from Google Docs (later)

**Goal:** For a project imported via C1, "Check Google Doc for changes" re-fetches it (re-picking if the token has expired). It matches chapters by `tabId` and shows per-chapter changes the author can accept as suggestions or a snapshot. It is one-way only.

**Out of scope**
- Write-back.
- Background polling or webhooks.

**Acceptance criteria**
- [ ] A text edit in tab 3 in Google appears as a change only in chapter 3.
- [ ] A new tab appears as a new chapter after confirmation.
- [ ] Local edits are never overwritten without an explicit accept.

**Depends on:** C1, snapshots and suggestions in the model.

### L4. Word round-trip review import (later)

**Goal:** Import a `.docx` that Carrel exported (C4) and that an editor marked up in Word. Map `w:ins`/`w:del` and comments with replies back to chapters through the `carrel-ch-*` bookmarks, creating a named review pass of suggestions and comments attributed to the editor. Untracked edits are detected by diff against the export snapshot.

**Acceptance criteria**
- [ ] A fixture edited in Word (insert, delete, comment with a reply, one untracked edit) produces the matching suggestions and comments on the right chapters.
- [ ] Accept-all yields the same text as Word's accept-all.
- [ ] A file whose bookmarks were removed falls back to paragraph diff, with a warning.

**Depends on:** C2, C4, and suggestions and review passes in the model.

### L5. Print-ready PDF (later)

**Goal:** Book-interior PDF with trim presets (5×8, 5.5×8.5, 6×9 in), mirrored margins with a gutter computed from page count per KDP's table, embedded fonts, no bleed, a chapter-opening style and running heads.

**Acceptance criteria**
- [ ] A KDP print previewer upload of a 300-page fixture reports no margin or font errors. This is a manual check.
- [ ] The gutter changes correctly across the page-count thresholds (unit test).

**Depends on:** C7.

### L6. Extra formats: RTF and ODT export, and the Ulysses/yWriter/Plottr importers (later; pick by demand)

**Goal:** A bucket intent, to be split when picked up.
- RTF export via Foundation.
- ODT export.
- yWriter `.yw7` import (chapters, scenes, characters, locations).
- Plottr `.pltr` JSON import (beats, characters, places).

**Acceptance criteria:** one fixture per format round-trips structure as described in the split intent.

**Depends on:** F1, F2.

### L7. Shortcuts, App Intents and share-sheet polish (later)

**Goal:**
- App Intents: Export project (preset), Get word count, Add text to inbox.
- Share-extension targets: send text or a file into the inbox, or import a file.

**Acceptance criteria**
- [ ] The "Export project as EPUB" Shortcut produces a file usable by the next Shortcut action.
- [ ] Sharing a `.docx` from Files starts the C2 import.

**Depends on:** F2, C2, the capture inbox (other owner).

### S1. Private OPDS feed for e-readers (stretch; replaces the Android read-only app)

**Goal:** The backend publishes a per-user, token-protected OPDS catalog with the latest EPUB of each opted-in project, so Boox/KOReader devices can download it over Wi-Fi.

**Out of scope**
- An Android app.

**Acceptance criteria**
- [ ] KOReader adds the catalog URL and downloads the current EPUB.
- [ ] Revoking the token stops access.
- [ ] Only opted-in projects are listed.

**Depends on:** C5, the backend (storage owner).

**Not filed (decided against):**
- Two-way Google Docs sync.
- Any automated AO3, Wattpad or Royal Road posting or download.
- Pandoc.
- An Android reader app (S1 plus sideloading replaces it).
- Final Draft/Fountain.
- World Anvil and Campfire importers.
- ProWritingAid and Grammarly API integrations.

---

## 4. Open questions for the owner

| # | Question | Why research can't settle it | Suggested default |
|---|---|---|---|
| Q1 | Where exactly do the first user's "chapter notes" live in Google Docs: child tabs, comments, text at the top/bottom of each tab, or a separate tab? Can we look at one real (or anonymised) doc? | It depends on her habits. It sets C1's default mapping | Child tabs → notes, comments → comments, and the preview lets her re-map. Test on a copy of her real doc before calling C1 done |
| Q2 | Does she (or will she) self-publish paperbacks, and with which tool (Vellum, Atticus, KDP direct, an agent or publisher)? | Taste and plans | Assume `.docx` hand-off to Vellum/Atticus, so print PDF is "later" (L5) |
| Q3 | Does she post fiction on AO3 today? | Decides whether the AO3 posting helper is v1 or later | If yes, build C9's helper in v1 (it's small); if no, ship plain HTML export only |
| Q4 | Comfort with a Google Cloud project under the owner's name. Brand verification needs a privacy policy URL, a homepage and a verified domain | Admin and legal | Do it: `drive.file` is non-sensitive, so it is brand verification only (~2–3 business days [V]) and no security assessment |
| Q5 | Should the open archive's chapter files be Markdown (readable, slightly lossy for exotic formatting, with sidecar JSON for the rest) or a JSON document tree (exact, unreadable)? | A taste trade-off between "I can read my files" and fidelity | Markdown + sidecar JSON for comments, suggestions and anchors. The spec states that Markdown + JSON together are lossless |
| Q6 | Drop the Android read-only app in favour of EPUB export, sideloading and an OPDS feed? | Owner's product taste | Yes, drop it |
| Q7 | Is "a dropbox" (requested capability 9) Dropbox the service? | Ambiguous wording | Treat it as an inbox. Dropbox the service is already covered through Files (C8 backup, and import/export pickers) with no SDK |

---

## 5. Sources

Google
- Docs API tabs: https://developers.google.com/workspace/docs/api/how-tos/tabs
- Docs API reference (Tab, TabProperties, DocumentTab, commentAnchors, CommentThread): https://developers.google.com/workspace/docs/api/reference/rest/v1/documents
- documents.get (scopes incl. drive.file; commentsViewMode): https://developers.google.com/workspace/docs/api/reference/rest/v1/documents/get
- Suggestions how-to: https://developers.google.com/workspace/docs/api/how-tos/suggestions
- Docs API release notes (comments/suggestions GA 30 Sep 2026): https://developers.google.com/workspace/docs/release-notes
- Workspace Updates blog on comments API: https://workspaceupdates.googleblog.com/2026/09/programmatic-comment-and-suggestion.html
- Docs API scopes: https://developers.google.com/workspace/docs/api/auth
- Drive scopes: https://developers.google.com/workspace/drive/api/guides/api-specific-auth
- Drive comments guide (opaque anchors): https://developers.google.com/workspace/drive/api/guides/manage-comments
- Export formats incl. Markdown: https://developers.google.com/workspace/drive/api/guides/ref-export-formats
- files.export 10 MB limit: https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export
- Download tabs (Current tab vs All tabs): https://support.google.com/docs/answer/15499791
- Takeout and downloads include comments and suggestions: https://support.google.com/docs/answer/9759608
- Picker overview: https://developers.google.com/workspace/drive/picker/guides/overview
- Desktop/mobile Picker: https://developers.google.com/workspace/drive/picker/guides/desktop-mobile-picker
- Restricted-scope verification / CASA: https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
- Unverified apps: https://support.google.com/cloud/answer/7454865
- Push notifications: https://developers.google.com/workspace/drive/api/guides/push
- Changes: https://developers.google.com/workspace/drive/api/guides/about-changes
- batchUpdate best practices: https://developers.google.com/workspace/docs/api/how-tos/best-practices
- Per-tab export URL (community, undocumented): https://dev.to/googleworkspace/exporting-individual-tabs-from-google-docs-as-pdfs-2903

AO3 / OTW (source code, read as the canonical text of the live site)
- Routes (API v2, works, chapters, import): https://github.com/otwcode/otwarchive/blob/master/config/routes.rb
- API base controller (token + archivist only): https://github.com/otwcode/otwarchive/blob/master/app/controllers/api/v2/base_controller.rb
- Works import action: https://github.com/otwcode/otwarchive/blob/master/app/controllers/works_controller.rb
- Generic import parser: https://github.com/otwcode/otwarchive/blob/master/app/models/story_parser.rb
- Limits, download formats, rate limits: https://github.com/otwcode/otwarchive/blob/master/config/config.yml
- Allowed HTML: https://github.com/otwcode/otwarchive/blob/master/config/initializers/gem-plugin_config/sanitizer_config.rb
- ToS strings (effective 19 Nov 2024; "interfere with or disrupt", "scraping Content in order to commercialize it"): https://github.com/otwcode/otwarchive/blob/master/config/locales/views/en.yml
- Download HTML templates: https://github.com/otwcode/otwarchive/tree/master/app/views/downloads
- ao3downloader README (Nov 2026 status, Cloudflare, rate limits): https://github.com/nianeyna/ao3downloader
- FanFicFare supported sites: https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites
- Note: archiveofourown.org returned HTTP 429 to every fetch, so the live ToS FAQ was not read.

Publishing and formats
- KDP ebook formats (MOBI fixed-layout ended March 2025): https://kdp.amazon.com/en_US/help/topic/G200634390
- KDP trim, margins, bleed: https://kdp.amazon.com/en_US/help/topic/G201834180 and https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
- KDP fonts embedded: https://kdp.amazon.com/en_US/help/topic/G201834260
- Draft2Digital FAQ (doc/docx/rtf/txt/odt; epub for ebook): https://www.draft2digital.com/faq/
- Vellum import (.docx, Heading 1): https://help.vellum.pub/importing/
- EPUB Accessibility 1.1: https://www.w3.org/TR/epub-a11y-11/
- European Accessibility Act: https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en
- Pandoc licence: https://raw.githubusercontent.com/jgm/pandoc/main/COPYING.md
- Pandoc manual (`--track-changes`): https://pandoc.org/MANUAL.html
- python-docx comments: https://python-docx.readthedocs.io/en/latest/user/comments.html
- Open XML SDK (MIT): https://github.com/dotnet/Open-XML-SDK
- Apple `NSAttributedString.DocumentType.officeOpenXML` (macOS only): https://developer.apple.com/documentation/foundation/nsattributedstring/documenttype/officeopenxml
- Readium Swift toolkit (BSD-3): https://github.com/readium/swift-toolkit
- swift-markdown (Apache-2.0): https://github.com/swiftlang/swift-markdown
- TextBundle: https://textbundle.org
- LanguageTool public API limits: https://dev.languagetool.org/public-http-api
- LanguageTool proofreading API: https://languagetool.org/proofreading-api
- LanguageTool repo (LGPL): https://github.com/languagetool-org/languagetool
- Harper (Apache-2.0): https://github.com/Automattic/harper

Other tools
- Dabble export: https://www.dabblewriter.com/docs/import-export-printing/export-your-manuscript
- scrivsidian (Scrivener → Obsidian, MIT): https://github.com/marcelb1973/scrivsidian
- PyWriter (yWriter, MIT, archived): https://github.com/peter88213/PyWriter
- Manuskript: https://github.com/olivierkes/manuskript
- Scrivener and Google Docs forum: https://forum.literatureandlatte.com/t/is-there-a-good-way-to-move-documents-from-google-docs-into-scrivener/120857
- Obsidian importer issue (Google Docs): https://github.com/obsidianmd/obsidian-importer/issues/237
- Wattpad terms (no crawling): https://policies.wattpad.com/terms
- Kindle Vella discontinued Feb 2025: https://en.wikipedia.org/wiki/Kindle_Vella

Not verified this session because pages were blocked (403/429/503) or the search budget ran out. Spot-check these before building C4, C5 and the Send-to-Kindle claims:
- Shunn's manuscript format page.
- Amazon's Send to Kindle help.
- Kobo, Apple Books and IngramSpark format pages.
- Atticus import help.
- Grammarly SDK status.
- Scrivener `.scrivx` internals.
- Novelcrafter, Ulysses, Plottr, Campfire and World Anvil export formats.
