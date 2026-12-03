> Research input, written 2026-12-03 by one of five independent researchers. Where it disagrees with `docs/architecture.md` or with an intent, those win. Its own proposed-intent IDs are cited from intents as `product <ID>`.

# Carrel Writer — product design research (non-AI core)

Date: 2026-12-03. Scope: the product as the writer sees it, for the native macOS and iPhone apps. Editor engine, sync and storage, AI, and import/export are covered by other researchers. Where this design needs something from them, it is listed under "Needs from other researchers".

Evidence labels:
- **[V]** verified at a source listed in Sources. The number refers to that list, e.g. [V:S12].
- **[A]** assumed. This is my judgment, or a claim I could not verify in this session.

Research came from web searches and page fetches. Many competitor pages are behind bot walls, so some facts rest on secondary reviews. Those are marked.

---

## 0. One-paragraph summary

Carrel Writer should be a **chapter-tabbed manuscript like Google Docs, where the world shows up in the prose without filling in forms**:
- You write in chapters listed in an always-visible sidebar.
- Each chapter has a notes panel with a to-do list. Open to-dos carry forward to the next chapter automatically.
- A world entry is a name, an optional line and some tags.
- Once an entry exists, its name is quietly underlined wherever it appears. You can peek at it on hover (Mac) or from a chip above the keyboard (iPhone), and names autocomplete as you type.
- Ideas land in one Inbox from anywhere, including voice, the Mac hotkey and the iPhone Action button. Filing one takes one gesture.
- Goals are gentle. The default unit is weekly rhythm, not a daily streak. Planned rest days exist, and there is never a "streak lost" screen.

Novelcrafter is the only writing app that auto-detects world names in the manuscript. It is browser-based, AI-centred, and built on tabbed forms. Scrivener, Dabble, Ulysses and Campfire do not detect names at all. **Native Apple, no forms, no AI by default, and the world woven into the prose is an unoccupied position.**

---

## 1. Decisions

Each decision gives the call, the reasoning, the rejected alternatives (*Rejected*) and what would change my mind (*Would change mind*).

### A. Positioning and pricing

**D1. Position as "a calm, native place to write chapters, where your world shows up in your prose." Do not compete as a worldbuilding database or an AI writing tool.**
- The gap is real. Novelcrafter is effectively the only manuscript tool that underlines world names across the text [V:S20,S21]. Its entries are a tabbed form (Details/Research/Relations/Mentions/Tracking, with typed custom details) [V:S19], and reviewers call the Codex "powerful but a time sink" [V-snippet:S28].
- Scrivener only offers a manual auto-complete list and no highlighting. Its forum suggests pasting names into Project Search as a workaround [V:S30,S31]. Dabble has manual highlighting only [V-snippet:S32].
- AI is a liability for positioning. 43% of surveyed fan-fiction writers oppose more AI, and 45.5% of writers use none [V:S40]. NaNoWriMo's 2024 AI stance led to board resignations and preceded its 2025 closure [V:S41,S50].
- *Rejected:* a worldbuilding-first product like World Anvil or Campfire (form-heavy, a crowded field); an AI-first product like Sudowrite or Novelcrafter (alienates the core audience).
- *Would change mind:* if the first user spends more time in world entries than in chapters after a month of use.

**D2. Table stakes for v1, all of which must exist before inviting anyone beyond the first user:**
- chapter sidebar with drag reorder
- daily and project word goals
- focus mode with dark/sepia themes
- auto-save with version history
- DOCX/PDF/EPUB/Markdown export (owned by the import/export researcher)
- reliable sync between Mac and iPhone (owned by the backend researcher)
- Google Docs import

These features are present in nearly every competitor [V:S1–S10]. Google Docs import is documented by none of the apps checked [V:S1–S10], so it is both table stakes for this user and a differentiator. Sync failures are the most emotional complaint: Scrivener iOS plus Dropbox losing work, reported as recently as March 2026 [V:S43].
- *Rejected:* shipping without export ("lock-in fear" is in the brief).

**D3. Pricing posture: free for the first user, then one simple subscription of about US$5–6/month or $40–50/year, plus an optional lifetime licence. Writing, reading and export are never locked. AI is a separate add-on later.**
- The non-AI market clusters around $4–8/month or $40–60/year:
  - Novelcrafter Scribe $4/month [V:S22]
  - Ulysses $5.99/month or $39.99/year [V:S3]
  - Ellipsus Plus $6 [V:S8]
  - Plottr $60/year [V:S27]
  - Novlr $8–16 [V:S7]
  - Scrivener $59.99 one-time plus $23.99 for iOS [V:S1,S2]
- Products priced at $12–20 draw complaints: Campfire Standard $12 [V:S24], LivingWriter $19.99 after roughly doubling [V:S5].
- Lifetime options are common (Dabble, Novlr, Plottr, Campfire, Ellipsus) and answer subscription fatigue [V:S5,S7,S8,S27]. Ulysses users resent losing write access when they stop paying [V:S3].
- Rule: if a subscription lapses, the writer keeps read, export and edit access to existing works. Only sync and premium features stop. [A]
- *Rejected:*
  - Campfire-style per-module pricing, which is confusing.
  - Word or project caps on a free tier, which hold writing hostage.
  - One-time paid upgrades only, which is hard for a solo developer to sustain alongside a sync backend.
- *Would change mind:* the backend researcher's cost per active user, or the owner wanting a free-forever product.

**Pricing landscape (Dec 2026)**

| App | Price | Label |
|---|---|---|
| Scrivener 3 | $59.99 Mac one-time; iOS $23.99 | V:S1,S2 |
| Ulysses | $5.99/month or $39.99/year | V:S3 |
| Dabble | Writer / Author / Bestseller tiers, about $23/month for Author; lifetime $699–899 | Aggregator, A:S4 |
| LivingWriter | $19.99/month or $149/year; $29.99 with AI | V:S5 |
| Atticus | $147 one-time | V:S6 |
| Reedsy Studio | Free core; Craft and Outlining add-ons at about $5–8 | Partly A:S9 |
| Novlr | Free; $8 / $16 per month (yearly); $499 lifetime | V:S7 |
| Ellipsus | Free; Plus $6/month; $99 lifetime | V:S8 |
| iA Writer | $49.99 Mac one-time | V:S10 |
| Bear Pro | about $3.99/month or $39.99/year | V, secondary:S11 |
| Novelcrafter | $4 / $8 / $14 / $20 per month | V:S22 |
| Sudowrite | $10 / $22 / $44 per month (annual rates) | V:S23 |
| Campfire | Free with limits; Standard $12/month | V:S24 |
| World Anvil | about $4.50–12 per month; sources conflict | A:S25 |
| LegendKeeper | $9/month or $90/year | V:S26 |
| Plottr | $60/year or $150 lifetime; Pro $9.99/month | V:S27 |

### B. Information architecture

**D4. The user sees exactly six nouns: Work, Chapter, Note, World entry, Idea and Tag. Links and mentions are relations, not objects.**
- The first user's mental model is a document with a tab per chapter, notes per chapter, and notes carried forward.
- Everything else maps onto these six:
  - Storylines are entries tagged `thread` (D9).
  - Beats are chapter to-dos and synopses (D16).
  - Scenes are in-text breaks (D5).
  - The inbox holds Ideas, which are notes with no home yet.
- *Rejected:* Novelcrafter's Acts/Chapters/Scenes plus Codex plus Snippets plus Chats [V:S19,S29], and Campfire's 17–18 modules [V:S24]. Both have too many nouns.
- *Would change mind:* the first user repeatedly asks for scene-level objects such as per-scene notes or reordering scenes across chapters.

**D5. No Scene object in v1. Chapters are the unit. A scene break (`* * *` or ⌘↩) inside a chapter shows as an indented, unnamed sub-row in the sidebar for navigation only. Chapters can be grouped under optional Part headers.**
- This mirrors Docs, which allows up to three levels of nested tabs [V:S60], while staying flatter.
- Scene sub-rows give the "always-visible outline" without a new concept.
- Future: let a scene break carry an optional title, which upgrades it to a named sub-row. That is the progressive-disclosure path to scenes.
- *Rejected:* Scrivener-style infinitely nested binder documents (the learning-curve complaint [A]).
- *Would change mind:* the import researcher finds most Docs users nest scenes as sub-tabs.

**D6. A world entry is: Name (required), one line (optional), tags (optional). Everything else sits behind "More". In order of disclosure:**
1. Body: free rich text, i.e. a note.
2. "Also called…" aliases. This appears the first time you open More, because detection needs it.
3. Image.
4. Facts: `Key: value` lines written in the body that the app recognises and shows as a small table. Later.
5. Relationships: links with an optional label. Later.

No empty fields are ever shown. A section appears only when it has content or when the user adds it from the "+" menu.
- Owner's "1 field, maybe 2 and some tags" is satisfied literally.
- World Anvil users call its character template "bloat" and asked for custom fields, which was declined [V-snippet:S25b]. Dabble's blank-page Story Notes are praised for simplicity [V:S4b].
- *Rejected:* typed field schemas such as Novelcrafter's custom details [V:S19] or World Anvil templates.
- *Would change mind:* users keep writing the same `Key: value` lines everywhere. Then promote Facts earlier, but still as free-form lines rather than a form.

**D7. Entry types are tags. There are five suggested "kind" tags with icons: person, place, thing, group, lore. Users may add their own kind tags. An entry's first kind tag sets its icon and colour; other tags are free labels.**
- Fixed types (Novelcrafter's character/location/object/lore/subplot/other, no custom types [V:S19c]) force a choice up front. User-defined schemas are form walls. Tags cost nothing and can be added later.
- A kind tag is optional. An untagged entry is just "entry" with a neutral dot.
- *Rejected:* fixed enumerated types; user-defined types with fields.
- *Would change mind:* there is no case where a kind tag must change behaviour, so I see no likely trigger.

**D8. Linking:**
- Prose is linked implicitly: names are detected, and the manuscript text never carries markup.
- Notes and entry bodies use explicit links. Typing `[[` or `@` opens the same name picker and inserts a link chip. Unlinked mentions of known names in notes are also detected, so explicit links are optional.
- Every entry and chapter shows an **"Appears in"** list: chapters where the name is mentioned, with context snippets, plus notes and entries that link to it.
- Novelcrafter's grouped Mentions tab and its distribution bar ("where a character disappears") are the best prior art [V:S21]. Obsidian Virtual Linker shows that links rendered over unmodified text keep files clean [V:S33]. Keeping markup out of the prose keeps export clean.
- *Rejected:* requiring `[[ ]]` in prose, as in Obsidian or LegendKeeper `@` [V:S26b]. It interrupts drafting and pollutes exports.

**D9. Storylines and threads are entries tagged `thread`. A chapter "involves" a thread when it mentions the thread's name or aliases, or when the writer adds the thread chip to the chapter.**
- One concept serves both world and plot.
- The Threads view (D17) is a chapter-by-thread grid derived from these links, which is Novelcrafter's Matrix idea [V:S29] without a new object.
- *Rejected:* a separate Plotline object as in Plottr [V:S27b].
- *Would change mind:* if threads need ordering and beats independent of chapters. That would be the later Timeline.

**D10. Every Work belongs to a World. By default the World is invisible, one per Work. Two or more Works can share a World, for a series or a fan-fiction fandom, and their entries are then shared.**
- The data model must have this from day one: an entry's owner is the World, not the Work. The UI to share is "later".
- Novelcrafter's series codex is all-or-nothing, and users have asked for a per-book include [V-title:S29b]. In v1 sharing is also all-or-nothing, but the model leaves room to change that.
- For fan fiction, one World per fandom is the natural unit [A].
- *Rejected:* a per-work codex only, where migrating later is painful.
- Needs from backend: an entry belongs to a World; a work references one World.

### C. Writing surface

**D11. Mac layout:**
- Left: the outline sidebar, always visible unless in focus mode. It shows Parts, Chapters with a status dot, scene sub-rows, and a selection word count.
- Centre: the chapter editor, one chapter per view.
- Right: the **Chapter panel**, toggled with ⌘⌥0. It has Synopsis, To-dos and Notes.
- Toolbar: goal ring, save status, focus button.

**iPhone layout:**
- Work → chapter list (the sidebar) → editor.
- The Chapter panel is a sheet, pulled up from a bottom handle or opened from the toolbar.
- Keyboard accessory bar: world chip (D13), to-do quick-add and goal ring.

Reasoning: chapter tabs that are always visible are what the first user likes about Docs. Docs mobile cannot even create tabs [V:S60], an opening for us.

- Continuous "read the whole manuscript" mode, like Scrivenings, is later.
- *Rejected:* one long document with headings (lag on long docs [V:S44]); a Notion-style page tree.

**D12. Carry-forward notes are to-dos that live once and show up in every later chapter until they are done. They are not copied.**

Each chapter panel has three parts:
1. **Synopsis** (one line).
2. **To-dos** (checklist).
3. **Notes** (free text).

How a to-do moves through the book:
1. A to-do belongs to the chapter where it was written (its origin).
2. When it is unchecked, it also appears at the top of every later chapter's To-dos, under "From earlier chapters". Each shows its origin ("from Ch 3") and a quiet age ("4 chapters ago"), with no red.
3. Checking it in any chapter marks it done *in that chapter*, which is recorded, and it disappears from later chapters. The origin chapter shows it struck through with "done in Ch 7".
4. Per item, the writer can:
   - **Hold for later**, which turns it into an **Open thread** shown in a work-level "Open threads" list rather than in every chapter. Use this for "to pay off later" setups.
   - **Send to chapter…**, which shows it only from a chosen chapter on.
   - **Not needed**, which closes it without counting as done.
5. Open threads can name a target chapter. When that chapter is opened, the thread surfaces there with "you planned to pay this off here".

The work's Open threads list (also in the sidebar footer, with a count) is the "setups and payoffs" ledger.

Reasoning:
- This reproduces the first user's manual forwarding with zero effort and no duplication.
- Rolling unfinished tasks forward is a familiar pattern in task apps [A].
- Showing everything forever would get noisy, so "Hold for later" moves long-term items out of the chapter flow.

*Rejected:*
- Copying notes into the next chapter, which creates duplicates and stale copies.
- One global to-do list, which loses chapter context.

*Would change mind:* the first user mainly forwards prose notes rather than tasks. Then add "Carry forward" on a whole note block too, using the same mechanism.

**D13. Entity highlighting is on by default but quiet. Known names get a thin dotted underline in the entry's kind colour at low contrast. Text colour is unchanged and the highlight never relies on colour alone.**
- Turned off in focus mode and print. Toggled with View ▸ Show World Names (⌘⇧W). Each entry has a "Don't highlight" switch.
- On Mac, hovering on a name for about 500 ms shows a **peek card**: name, line, tags, image if present, the first 3 lines of the body, and "Appears in N chapters", with Open and Edit buttons. ⌘-click opens the entry in the right panel.
- On iPhone, a tap must place the caret, so peeking cannot be on tap. When the caret is inside a known name, a **world chip** with the entry name appears in the keyboard accessory bar. Tapping the chip opens the peek as a half-sheet. Long-pressing a highlighted name also offers "Peek" in the edit menu.

Reasoning: highlighting must not turn prose into a hyperlink soup. Novelcrafter uses underline plus click-to-preview and a global tracking toggle [V:S20]. Obsidian Virtual Linker suppresses repeats and skips the line being typed [V:S33].

Additional rules:
- Do not highlight inside the sentence currently being typed until the caret leaves the word (avoids flicker).
- Optionally highlight only the first mention per paragraph. This is a setting, default all, because a dotted underline is quiet enough. [A]

*Rejected:* highlighting all nouns via NLP, which the owner's wording could be read as asking for (too noisy). Only known entries are highlighted; unknown capitalised names are only suggested (D15).

*Would change mind:* the first user finds dotted underlines distracting. Fall back to the first mention per paragraph only.

**D14. Matching rules for the detection engine, a contract for the editor-engine researcher:**
1. Whole-word matching on word boundaries from the system tokenizer, which handles CJK and Thai without spaces [A: NLTokenizer].
2. Possessives (`'s`, `’s`, trailing `'`) and regular plurals match automatically. Irregular plurals are aliases. Novelcrafter handles regular plurals but not possessives [V:S20].
3. Case:
   - Multi-word names are case-insensitive.
   - Single-word names that are also common dictionary words (Will, May, River, Hope, Rose) automatically become **case-sensitive**. Capitalised at the start of a sentence they still count, unless excluded.
   - The rule is shown in the entry ("Matches only 'Will' with a capital W"), and the writer can override it.
   - Novelcrafter makes this a manual per-entry checkbox [V:S20,S20b]. Doing it automatically is our improvement [A].
4. Apostrophes, curly quotes and diacritics are normalised: "Atz'trajan" with any apostrophe, "Zoë" and "Zoe". Novelcrafter has a bug here [V-title:S28b].
5. The longest match wins: "Li Na" beats "Na". When an alias belongs to two entries (Lina and Li Na → "Na"), the mention is *ambiguous*. It gets a split underline style, and its peek shows both with "This one is…", which pins that occurrence [V-title:S28b for the failure].
6. Per-entry exclusions ("not when 'will power'"). From a mention, the context menu offers **"Not a mention here"** (pins that one occurrence) and **"Never match this word"** (adds an exclusion).
7. Detection runs incrementally on changed paragraphs. The full scan runs in the background. Typing must never wait on it [A; performance not documented by any app, S33].

**D15. Create entry from selection is a single gesture.**
- Select text, then press ⌘E or choose "Add to World" from the context menu or the iPhone edit menu.
- A popover appears with the name pre-filled, a one-line field and tag chips (kind suggestions first). Return saves.
- Every other mention lights up immediately. That moment *is* the onboarding for the feature.
- Under "Add to World" there is also **"Add as nickname of…"**, which appends the selection as an alias of an existing entry.
- **Rename everywhere:** renaming an entry offers to replace the old name in the manuscript, with a preview list.

Later: a "Names you've used but not added" section at the bottom of the World list. It shows capitalised non-dictionary tokens that appear three or more times, each with a one-click Add, and is never shown in-text. Sudowrite treats "un-underlined means unknown" as a prompt [V-snippet:S23b]. I keep that signal out of the prose to avoid nagging [A].

**D16. Name autocomplete appears only after three typed characters that prefix-match a known name or alias and are not already a complete dictionary word.**
- It shows as inline grey ghost text. Tab accepts on Mac. On iPhone the suggestion appears in the accessory bar, and tapping it accepts.
- It never inserts on space or Return. After two ignored suggestions for the same prefix in a session, it stops suggesting that prefix. It can be turned off in Settings.
- Scrivener's manual project auto-complete list is the only prior art [V:S30]. Ghost text that requires explicit acceptance is the least intrusive pattern [A].
- *Rejected:* a popup menu (heavy), accepting on space (accidental names).

**D17. Comfort features in v1:**
- Focus mode (⌘⇧F) hides the sidebar, panel and toolbar. The current paragraph can optionally be kept in full contrast while others dim.
- Typewriter scrolling: off by default, toggle in View.
- Themes: Light, Sepia, Dark, plus follow-system.
- Fonts: a book serif (New York), a sans (SF Pro), a mono-ish "draft" face, Atkinson Hyperlegible and OpenDyslexic.
- Line width: narrow / medium / wide. Size follows Dynamic Type (D33).

This is table stakes [V:S3,S7,S9], and dark mode behind a paywall (Reedsy) is resented [V:S9]. All themes are free.

### D. Planning (kept light)

**D18. Planning tools by tier:**

| Tier | Tools |
|---|---|
| **v1** | Chapter synopsis line, status and to-dos (in the sidebar and panel); the Open threads list |
| **Later** | **Board**: chapters as cards with synopsis and status, drag to reorder; the same data as the sidebar, so not a new concept. **Threads grid**: chapters × `thread` entries, cells filled by mentions or chips (D9). **Beat starters**: optional pre-filled to-do lists for a chapter ("Three-act starter"), applied only when asked |
| **Stretch** | **Timeline**: in-world chronology, built from an optional date line on entries and chapters |
| **Never** | Mandatory structure templates; Gantt or calendar plotting; maps editor; magic, religion and language modules; relationship-graph editor (a read-only graph from links could arrive later) |

"One field simple" holds because every planning view shows existing data (chapters, entries, links) and nothing has to be filled in for a view to work.

Prior art: Dabble Plot Grid [V:S4b], Plottr plotlines grid [V:S27b], Novelcrafter Matrix [V:S29], Scrivener corkboard [V:S1].

- *Would change mind:* the first user plans heavily before drafting. Then promote Board to v1.

### E. Capture and the Inbox

**D19. "Dropbox" is an Inbox: one account-wide list called Ideas. Every capture lands there.**
- Each idea can be text, voice (audio plus transcript) or an image.
- It can optionally carry a work. Capture inside a work pre-fills it.

**Filing is one gesture:**
- Mac: drag the idea onto a chapter or entry in the sidebar, or press ⌘→ to open a "File to…" picker with recents and search.
- iPhone: swipe right to File, which opens the same picker.

**Filing targets:**

| Target | What happens |
|---|---|
| Chapter | Asks "Notes or To-do?"; default is Notes |
| World entry | Appended to the body |
| New entry | Idea text becomes the line |
| Open threads | Becomes an open thread |
| At cursor | Inserted at the cursor in the current chapter (Mac drag into the editor) |

The filed idea keeps a "from Inbox, Dec 3" stamp. There is no inbox-zero guilt: there are no badges by default and ideas can live there forever.

Alternative reading: Dropbox the cloud service. Keep it as an open question (Q1). Export or backup to Dropbox belongs to the import/export and backend researchers.

- *Rejected:* a separate inbox per work (ideas often arrive before you know where they go).

**D20. Capture surfaces by tier, ordered by value for effort:**

| Tier | Surfaces |
|---|---|
| **v1, iPhone** | An App Intent "New Idea" (text or voice), which brings Shortcuts, Siri, the Action button and a Control Center / Lock Screen control almost for free [V:S51,S52]; a share extension (text, links, images to Inbox); in-app "+" |
| **v1, Mac** | Menu bar extra plus a global hotkey (default ⌃⌥Space, configurable) that opens a small floating capture panel, as in Drafts and Things [A]. Return saves to Inbox, ⌘Return saves and opens |
| **Later** | Home and Lock Screen widgets (goal ring plus capture button); a Mac Services menu item |
| **Stretch** | Watch app with one big record button and a complication, as in Just Press Record and Whisper Memos [V:S53,S54] |

**D21. Voice ideas are v1 on iPhone.**
- Record → keep the audio file → transcribe on-device with Apple's SpeechAnalyzer/SpeechTranscriber (iOS/macOS 26, on-device, about 10 languages at launch) [V:S55].
- Fall back to DictationTranscriber where SpeechTranscriber is unavailable [V:S55b].
- The transcript is editable, and the audio stays playable on the idea.
- This is not an AI feature as the owner frames it. It is local dictation and should not be gated behind the AI switch [A]. Flagged as open question Q5.
- Needs from the AI researcher: confirm that "AI hidden" does not include on-device transcription.

### F. Goals and encouragement

**D22. Goals:**
- One optional **daily word target**, offered once at onboarding and in the goal ring menu.
- One optional **project goal**: a total and a deadline. Carrel computes today's target from the words remaining and the writing days left, excluding rest days, and **re-spreads silently** when you fall behind. It shows today's smaller or larger number, never a deficit.
- Chapter targets are later.

Prior art: Dabble deadline goals with weekends off by default and one-off days off [V:S56,S56b]; Scrivener deadline-calculated targets [V:S57]; Pacemaker adaptive schedules [V:S58].

- *Rejected:* a fixed 50k-in-30-days preset as the default. NaNoWriMo's successors moved toward flexible goals [V:S50b].

**D23. What counts:**
- **"Words written" = new words you typed.** Pasted or imported text is excluded, as in Dabble's rule that typed writes over 50 words at a time do not count [V:S56c]. Deleting words never subtracts from today.
- Net change appears only in Stats.
- **Editing days count.** A day counts as a writing day if you hit your word target, or spent ≥ 20 active minutes in the editor (configurable), or marked a chapter Revising/Done.
- Scrivener's "allow negatives" confusion and Dabble requests to not count deletions show the pain [V:S57,S56d]. Revision-target requests are long-standing on the Scrivener forum [V:S57b].

**D24. Rhythm, not streaks:**
- The primary display is **"writing days this week"**: e.g. 4 of 5, against a weekly rhythm the writer sets, default 5 days. Plus a **run of weeks** where the rhythm was met.
- **Rest days:** schedule recurring rest days such as weekends, or **pause** for a day, a week or up to a date, as with Apple Activity pause rings [V:S59]. Pausing keeps the run intact.
- **Earned grace:** each completed week banks one grace day, up to two, which silently covers a missed day.
- **A broken run is never shown as lost.** The UI shows the current week's progress and the lifetime total of writing days.

Silverman and Barasch (JCR 2023, seven studies) found that highlighting broken streaks reduces later engagement, especially when people blame themselves, and that repairability softens this [V:S48]. "Emergency reserves" help adherence [V:S49]. Duolingo's own data shows streak freezes help retention, but its loss-aversion framing draws backlash [V:S47,S47b].

- *Rejected:* a Duolingo-style daily streak with repair purchases; leaderboards.
- *Would change mind:* the first user explicitly wants a daily streak. Offer "daily rhythm = 7" with grace, which is the same engine.

**D25. Celebration is quiet and grown-up.**
- The goal ring fills, then gives a soft haptic (iPhone) and a single soft chime (Mac, off by default).
- A short line of text: "Goal met: 1,042 words today."
- Milestone cards at first chapter done, 10k/25k/50k/100k words, and a finished draft. Each card can be saved or shared as an image.
- No mascots, XP, monsters or confetti by default. A confetti toggle exists.
- 4thewords' game frame is liked by gamers but criticised for turning sessions into "finish the next fight" [V:S46].
- Reduce Motion is respected.

**D26. Goal UI:**
- Mac: a small ring in the window toolbar. Clicking it opens a popover with today, the week and a timer. An optional menu bar extra shows the ring.
- iPhone: the ring in the editor toolbar and accessory bar, plus a home and lock-screen widget (later).
- **Sprint timer** (later): a 15/25/45-minute sprint with a Live Activity on iPhone, which also appears in the Mac menu bar via macOS 26 [V:S52].
- **Stats** (later): a calendar heatmap of writing days, words per day and week, a per-chapter word table, and lifetime totals.

### G. Drafts and versions as the user sees them

**D27. Saving:**
- Saving is continuous and never manual. ⌘S does nothing harmful and flashes "Saved".
- A status label in the toolbar shows one of: "Saved", "Saved on this Mac · Syncing…", "Saved on this Mac · Offline", "Synced ✓".
- Hovering or tapping the label shows the last sync time and "Last backup: today 09:12".

Visible, honest state answers the first user's safety worry and the silent-sync-loss complaints [V:S43].

Needs from backend: per-device sync state, backup timestamps and conflict policy. **Never silently overwrite.** On conflict, keep both and show "Two versions of Chapter 4 — compare".

**D28. Version history per chapter:**
- History is the Mac standard: File ▸ Revert To ▸ Browse History, and ⌥⌘H.
- A chapter side panel shows automatic snapshots (hourly while editing, plus on session end) and **named milestones** ("Before I cut the prologue"), created with ⌘⇧S or "Mark this version".
- Pick a version to see an inline **compare**: deletions struck through, additions highlighted. **Restore** replaces the chapter after taking a snapshot first. **Copy text** is also available.

Scrivener snapshots with compare are the model [V:S1].

**D29. Named drafts are later, not v1.**
- "Save as Draft 2" freezes a whole-manuscript milestone across all chapters, with notes and to-dos as they were. The working copy continues.
- Old drafts open read-only side by side and can be exported.
- No parallel branches.

**D30. Chapter status is fixed at four states: Idea, Drafting, Revising, Done.**
- Shown as a dot in the sidebar, set from the panel or the context menu.
- Moving a chapter to Done offers a small celebration (D25) and asks about any open to-dos ("Carry 2 to-dos forward?").
- Custom statuses are later, if ever.

### H. Collaboration as the user sees it

**D31. The smallest valuable first step is "Share for feedback": a private link to a read-and-comment web reader for beta readers. No account is needed, just a name. Comments come back into the Mac/iPhone margin, grouped per chapter, and can be resolved.**
- Beta readers will not install a Mac app. Fan-fiction betaing happens in shared Google Docs and Discord [V-snippet:S44b], and authors complain about feedback scattered across messenger, email and Docs [V-snippet:S45]. A per-chapter comment inbox solves the real pain.
- **I disagree with a native-only posture here.** A small web *reader* (not a web editor) is the cheapest way to make collaboration work. Flagged for the client-tech and backend researchers, and as open question Q3.

Roles, in order of arrival:

| Role | Tier |
|---|---|
| Reader | v1 of collaboration |
| Commenter | v1 of collaboration |
| Editor-with-suggestions, which creates suggestions the author accepts or rejects | Later |
| Live co-editing | Stretch |

- **"Shared with me"** is a shelf in the app's library for people who do have the app.
- *Rejected:* building real-time co-editing first (heavy CRDT work for a minority need).
- Ellipsus shows that co-editing is a distinctive niche, not table stakes [V:S8].

### I. Notifications

**D32. Notifications are off by default except for the ones the writer turns on in context.**

| Category | Default |
|---|---|
| Goal reminder | Off. Offered once, after the writer has written on three days, as "Want a nudge at the time you usually write? (8:30pm)". Then sent only on planned writing days when today's goal is not met, worded positively ("Your chapter is waiting"), never "Don't lose your streak" |
| Collaborator comments | On when a share is created, and bundled: at most one per hour per work |
| Milestone celebration | In-app only |
| What's new | In-app only: a single sheet on first launch after a meaningful update, plus a Help ▸ What's New page. Never push |
| Weekly recap | Opt-in |

There is never marketing push, and never a lapsed-streak or loss-aversion notification. All of this lives in Settings ▸ Notifications, with one switch per category. Reasoning: S47b, S48, and the guilt findings in D24.

### J. Onboarding

**D33. First run takes under 60 seconds to the first word.**
1. A welcome screen with one large button, **"Start writing"**, and a secondary **"Bring in a Google Doc"**.
2. "Start writing" creates a work called "Untitled" with "Chapter 1" and the caret blinking. No account, form or tour is required first.
3. The account and sync prompt appears later, non-blocking, after the first session ("Keep this safe on all your devices"). Needs from backend: local-first before sign-in.
4. Contextual tips, at most one per session, three in total:
   - After about 200 words: "Select a name and press ⌘E to add it to your world."
   - On first opening the panel: "To-dos you don't finish here follow you to the next chapter."
   - On first goal: the goal ring.

**Import:** a Google Doc with tabs becomes a work with one chapter per tab. Chapter notes found under a notes heading or tab are mapped to Notes where detectable. Mapping details belong to the import researcher.

**Sample project:** not created by default. Help ▸ "Open sample story" offers a short public-domain-based sample with a few world entries, so highlighting and carry-forward are visible.

- *Rejected:* a mandatory account first; a full tour; a template picker.

### K. Accessibility and comfort (must be designed in from the start)

**D34. Non-negotiables at the foundation tier:**
1. Dynamic Type across all UI on iPhone, and editor text size independent of UI size.
2. VoiceOver:
   - World mentions are exposed as links, with a custom rotor "World names".
   - The peek is reachable through actions.
   - The goal ring has a value label ("612 of 1,000 words").
   - Carry-forward items announce their origin.
3. No meaning by colour alone: underline styles and status dots also carry shape or text.
4. Respect Reduce Motion, Increase Contrast and Reduce Transparency, including Liquid Glass surfaces.
5. A full keyboard path on Mac: sidebar, editor, panel, inbox and every command in menus with shortcuts.
6. Right-to-left and bidirectional text in the editor and in names. Detection runs on tokenizer boundaries rather than ASCII rules. Word counting is locale-aware (CJK characters). Needs from the editor-engine researcher.
7. Fonts include Atkinson Hyperlegible and OpenDyslexic (SIL Open Font License [A]), plus line-spacing and paragraph-spacing settings.
8. Themes meet WCAG AA contrast. Sepia and dark are tested with highlights visible.

These are expensive to retrofit, especially RTL in the editor and tokenizer-based matching. [A]

### L. Additions (mine, not asked for) and cuts

**My additions:**
- **D35. "Pick up where you left off."** Opening a work restores the chapter, scroll position and caret. A one-line strip shows "Last time: 640 words in Ch 7 · 2 to-dos waiting". Core v1, cheap and high comfort.
- **D36. Rename everywhere** (D15) and **"Appears in" distribution bar** per entry. Core v1.
- **D37. Visible safety net.** A Settings ▸ Backups page lists recent automatic backups, with "Export everything now (Markdown + DOCX zip)" one click away. Core v1 UI; mechanics belong to backend and export. This directly answers the first user's fear [V:S43].
- **D38. Read mode.** A paginated, book-styled read-only view of the whole manuscript on iPhone and Mac, for reading your own work back. Later. It is also the seed of the Android e-reader stretch.
- **D39. Promise copy:** "Your words are yours. We never train on your writing." Shown at onboarding and in Settings. Fan-fiction writers care about scraping and consent [V:S42], and AO3 had about 12.6M works scraped in 2025 [V:S42]. Legal wording is open question Q7.

**Cuts and deferrals of things asked for, or implied:**
- "Highlight nouns" is narrowed to **known entries only** (D13).
- AI art, AO3 integration, the Android reader and Watch stay stretch, as the owner already marked.
- **Live co-editing** is deferred behind share-for-feedback (D31).
- **Timeline and relationships** are deferred (D18).
- **Custom fields and custom statuses** are deferred, probably indefinitely.
- **Scenes as objects** are deferred (D5).

---

## 2. Proposed intents

Tiers:
- **foundation**: needed before anything else is usable.
- **core v1**: needed for the first user to switch from Docs.
- **later**: after v1, before wider launch.
- **stretch**: optional.

IDs (P01…) are local to this report.

### P01. User-facing object model
- **Tier:** foundation. **Deps:** backend storage choice.
- **Goal:** Define and implement the user-visible model (World, Work, Part, Chapter, Note, To-do, Entry, Idea, Tag, Link/Mention) so that every later piece builds on one vocabulary. Entries belong to a World; a Work references one World (D10).
- **In:** entities and relations; chapter order; to-do origin/done-in/state; entry name/line/tags/aliases/body; idea source and attachments.
- **Out:** sync protocol; scenes as objects; custom fields; collaboration ACLs.
- **Acceptance:**
  - A schema document lists every entity and field with which UI surfaces it.
  - A work can be created, and has an implicit World.
  - An entry created in a work is visible from a second work only when the two share a World.
  - A to-do stores its origin chapter and, when completed, its done-in chapter.
  - Model unit tests pass.

### P02. Mac app shell: sidebar, editor, chapter panel
- **Tier:** foundation. **Deps:** P01, editor engine.
- **Goal:** Build the three-pane Mac window (D11) with an always-visible chapter outline, so the first user has their "tab per chapter" view from day one.
- **In:** sidebar with works and chapters; open chapter in editor; toggle the right panel; toolbar placeholders for goal and save status; standard menus and shortcuts.
- **Out:** board view; multiple windows per work (later).
- **Acceptance:**
  - Clicking a chapter opens it in under 200 ms for a 10k-word chapter.
  - The sidebar and panel toggle with ⌘⌥S and ⌘⌥0.
  - Every command is reachable from the menu bar.
  - The window restores its layout on relaunch.

### P03. iPhone app shell
- **Tier:** foundation. **Deps:** P01, editor engine.
- **Goal:** Build the iPhone navigation Library → Work → Chapters → Editor, with the chapter panel as a sheet and a keyboard accessory bar (D11).
- **In:** navigation; panel sheet; accessory bar with slots for the world chip, to-do add and goal ring.
- **Out:** iPad-specific layout (later); widgets.
- **Acceptance:**
  - From launch, the last-open chapter is editable in one tap or less.
  - The panel sheet opens without dismissing the keyboard.
  - The layout works at the largest Dynamic Type size without truncating chapter titles beyond two lines.

### P04. Chapter editor basics and save status
- **Tier:** foundation. **Deps:** P02/P03, editor engine, backend.
- **Goal:** Provide a calm rich-text chapter editor with minimal styles and continuous auto-save, with a visible, honest save/sync status (D27).
- **In:** paragraphs, italic, bold, headings (two levels), scene break (D5), word count for chapter and selection, save-status label with the states from D27.
- **Out:** comments; track changes; footnotes (ask the editor-engine researcher).
- **Acceptance:**
  - Text typed is persisted locally within 2 s with no user action.
  - Killing the app loses at most 2 s of typing.
  - The status label shows Offline when the network is off, and Synced after reconnection.
  - A scene break appears as a sub-row in the sidebar.

### P05. Chapter organisation and status
- **Tier:** core v1. **Deps:** P02, P03.
- **Goal:** Let writers add, rename, reorder, group (Parts) and set the status (Idea/Drafting/Revising/Done) of chapters, with a one-line synopsis (D5, D30).
- **In:** drag reorder on Mac; edit mode on iPhone; Part headers; status dot; synopsis in panel; word count per chapter.
- **Out:** nested chapters; custom statuses; board view (P27).
- **Acceptance:**
  - Reordering by drag persists and syncs.
  - Status is shown as a dot with a VoiceOver label.
  - Setting Done prompts about open to-dos.
  - The synopsis is visible as a sidebar tooltip on Mac.

### P06. Chapter notes and to-dos panel
- **Tier:** core v1. **Deps:** P04.
- **Goal:** Each chapter has a Synopsis, To-dos and free Notes in the side panel or sheet. This replaces the first user's per-chapter notes in Docs.
- **In:** checklist add, check and reorder; rich-text notes; quick-add to-do from the accessory bar and with ⌘⇧T.
- **Out:** carry-forward behaviour (P07); links in notes (P12).
- **Acceptance:**
  - A to-do can be added without leaving the editor via a keyboard shortcut.
  - Notes support the same styles as the editor.
  - The panel content follows the selected chapter.

### P07. Carry-forward to-dos and Open threads
- **Tier:** core v1. **Deps:** P06.
- **Goal:** Unfinished to-dos appear in later chapters until done, and long-term items move to a work-level Open threads list with optional target chapters (D12).
- **In:**
  - "From earlier chapters" group with origin and age.
  - Done-in recording.
  - Hold for later, Send to chapter…, Not needed.
  - Open threads list with count in the sidebar footer.
  - Surfacing in the target chapter.
- **Out:** carrying whole note blocks (follow-up if requested); threads grid (P28).
- **Acceptance:**
  - A to-do unchecked in Ch 3 appears in Ch 4–N.
  - Checking it in Ch 6 removes it from Ch 7+ and shows "done in Ch 6" in Ch 3.
  - "Hold for later" removes it from chapters and lists it under Open threads.
  - A thread with a target of Ch 10 surfaces when Ch 10 opens.
  - No to-do is ever duplicated in storage.

### P08. World entries: quick create, list, entry page
- **Tier:** core v1. **Deps:** P01, P02/P03.
- **Goal:** Make a world entry as light as "name, line, tags", with More revealing body, aliases and image only on demand (D6, D7).
- **In:**
  - World list grouped by kind tag, with search.
  - New Entry popover.
  - Entry page with progressive sections.
  - Five suggested kind tags with icons, plus user tags.
  - "Don't highlight" switch.
- **Out:** Facts table; relationships; per-entry history/progressions.
- **Acceptance:**
  - Creating an entry needs only a name and Return.
  - An entry with only a name shows no empty fields.
  - Aliases are added from "Also called…".
  - Entries can be filtered by tag.
  - Delete supports undo.

### P09. Mention detection engine
- **Tier:** core v1. **Deps:** P08, editor engine.
- **Goal:** Find mentions of entry names and aliases in chapters and notes, following the matching contract in D14, fast enough to run while typing.
- **In:**
  - Tokenizer boundaries.
  - Possessives and regular plurals.
  - Automatic case-sensitivity for dictionary-word names, with override.
  - Apostrophe and diacritic normalisation.
  - Longest match wins.
  - Ambiguity marking.
  - Exclusions and per-occurrence "not a mention".
  - Incremental updates.
- **Out:** NLP noun or unknown-name suggestions (P31); non-Latin-script tuning beyond tokenizer correctness.
- **Acceptance:**
  - A test corpus covers Will vs will, May at sentence start, "Lina"/"Li Na"/"Na", "Atz'trajan" with either apostrophe, "Zoë"/"Zoe", "Wolf's" and "Wolves" (alias), and all cases pass.
  - Re-detection after a keystroke in a 10k-word chapter with 500 entries takes under 16 ms on an M1 or recent iPhone.
  - A full scan of a 150k-word work finishes in the background without blocking typing.

### P10. In-editor highlighting and peek
- **Tier:** core v1. **Deps:** P09.
- **Goal:** Show known names quietly in prose and let the writer glance at an entry without leaving the sentence (D13).
- **In:**
  - Dotted underline in the kind tint.
  - Global toggle ⌘⇧W.
  - Auto-hidden in focus mode.
  - Mac hover peek card and ⌘-click to open.
  - iPhone world chip in the accessory bar and "Peek" in the edit menu.
  - Ambiguous-mention picker.
- **Out:** first-mention-only option (a follow-up if noise is reported).
- **Acceptance:**
  - Highlights never change text colour or layout metrics.
  - The peek appears after about 500 ms of hover and dismisses on mouse-out or Esc.
  - On iPhone, a tap still places the caret, and the chip appears when the caret is in a name.
  - VoiceOver exposes mentions via a "World names" rotor.

### P11. Create entry from selection, add nickname, rename everywhere
- **Tier:** core v1. **Deps:** P08, P09.
- **Goal:** Make growing the world a one-gesture act from inside the prose (D15).
- **In:** ⌘E or "Add to World" popover; "Add as nickname of…"; rename with a manuscript replace preview.
- **Out:** suggestions for unknown names (P31).
- **Acceptance:**
  - Selecting "Mara" and pressing ⌘E then Return creates the entry, and all occurrences highlight within 1 s.
  - "Add as nickname" appends an alias.
  - Rename shows every occurrence with context, replaces only the confirmed ones, and supports undo.

### P12. Links in notes, backlinks and "Appears in"
- **Tier:** core v1. **Deps:** P09.
- **Goal:** Connect entries, notes and chapters with `[[`/`@` links in notes, plus automatic "Appears in" lists and a distribution bar (D8, D36).
- **In:** link picker in notes and entry bodies; Appears in lists grouped by chapter and note with snippets; distribution bar across chapters.
- **Out:** labelled relationships; graph view.
- **Acceptance:**
  - Typing `[[Ma` offers matching entries, and choosing one inserts a chip.
  - The entry page lists chapters mentioning it, with snippets, and jumps to the mention.
  - The bar shows one tick per chapter with mentions.

### P13. Name autocomplete
- **Tier:** core v1. **Deps:** P09.
- **Goal:** Offer known names as quiet ghost-text completions that never insert on their own (D16).
- **In:**
  - Three-character prefix trigger.
  - Ghost text with Tab accept on Mac.
  - Accessory-bar suggestion on iPhone.
  - Suppression after two ignores per prefix per session.
  - Settings toggle.
- **Out:** completing common words; AI completion.
- **Acceptance:**
  - Typing "Mar" with entry "Maravel" shows ghost "avel".
  - Space or Return never accepts.
  - No suggestion appears when the typed word is a complete dictionary word.
  - It can be disabled in Settings.

### P14. Focus, typewriter scrolling, themes, fonts
- **Tier:** core v1. **Deps:** P04.
- **Goal:** Give the writing surface the comfort features writers expect (D17).
- **In:**
  - Focus mode, with optional paragraph dimming.
  - Typewriter scrolling.
  - Light, Sepia, Dark and System themes.
  - Five fonts including Atkinson Hyperlegible and OpenDyslexic.
  - Line width and line spacing.
- **Out:** user-made themes (later); export styling.
- **Acceptance:**
  - ⌘⇧F enters and leaves focus mode.
  - Typewriter mode keeps the caret line vertically fixed.
  - All themes pass WCAG AA for body text and highlights.
  - Font choice applies on Mac and iPhone and syncs.

### P15. Ideas inbox and one-gesture filing
- **Tier:** core v1. **Deps:** P06, P08.
- **Goal:** Give all captured ideas one home and let them be filed to a chapter (notes or to-do), entry, new entry, open thread or cursor in one gesture (D19).
- **In:**
  - Inbox list on Mac and iPhone.
  - Text, image and voice items.
  - Optional work tag.
  - Mac drag to sidebar and ⌘→ picker.
  - iPhone swipe to File.
  - "From Inbox" stamp.
- **Out:** auto-filing suggestions (AI, hidden); Dropbox-service integration.
- **Acceptance:**
  - An idea can be filed into Ch 4 To-dos in at most two interactions on each platform.
  - Filed ideas leave the Inbox and keep their capture date.
  - The Inbox shows no badge by default.

### P16. Mac quick capture: global hotkey and menu bar
- **Tier:** core v1. **Deps:** P15.
- **Goal:** Capture an idea from any app on the Mac in under 3 seconds (D20).
- **In:** menu bar extra; configurable global hotkey; floating capture panel; Return to save, Esc to cancel.
- **Out:** Services menu (later); screenshots in the capture panel.
- **Acceptance:**
  - The hotkey opens the panel over a full-screen app.
  - Return saves to Inbox and returns focus to the previous app.
  - The hotkey can be changed or disabled.

### P17. iPhone quick capture: App Intent, control, share extension
- **Tier:** core v1. **Deps:** P15.
- **Goal:** Capture from the Action button, Control Center, Lock Screen, Siri, Shortcuts and the share sheet (D20).
- **In:** "New Idea" App Intent (text and voice variants); Control Center and Lock Screen control; share extension for text, URL and image.
- **Out:** widgets (P30); Watch (P35).
- **Acceptance:**
  - Assigning the Action button to "New Idea (voice)" starts recording within 1 s of the press.
  - Sharing text from Safari lands it in the Inbox with the source URL.
  - The control works from the Lock Screen.

### P18. Voice ideas with on-device transcription
- **Tier:** core v1. **Deps:** P15, P17; confirm with the AI researcher.
- **Goal:** Record spoken ideas, keep the audio, and transcribe on-device with SpeechAnalyzer, falling back to DictationTranscriber (D21).
- **In:** record UI; playback; editable transcript; language from system with an override; fallback when a locale or device is unsupported.
- **Out:** summarising or organising transcripts (AI); cloud transcription.
- **Acceptance:**
  - A 60 s English memo is transcribed on-device with no network.
  - The audio stays playable on the idea.
  - On an unsupported device the idea saves as audio with a "transcript unavailable" note and no error.

### P19. Goals: daily target, project deadline, counting rules
- **Tier:** core v1. **Deps:** P04.
- **Goal:** Count typed words honestly and compute today's target from an optional daily goal and an optional deadline goal with rest days (D22, D23).
- **In:**
  - Typed-words counter that excludes paste and import and ignores deletions for today.
  - Net words in stats.
  - Active-minutes tracking.
  - Writing-day rule.
  - Deadline goal with silent re-spread and rest days.
- **Out:** chapter targets (later); sprints (P21).
- **Acceptance:**
  - Pasting 500 words adds 0 to today.
  - Deleting 200 words does not reduce today.
  - Falling behind changes today's target, and no "behind by" text appears anywhere.
  - Twenty active minutes with no new words counts as a writing day.

### P20. Goal ring, rhythm, rest and celebration
- **Tier:** core v1. **Deps:** P19.
- **Goal:** Make progress glanceable and encouraging without guilt: toolbar ring, weekly rhythm, pause or rest days, earned grace, and quiet celebration (D24–D26).
- **In:**
  - Ring in the Mac toolbar and iPhone editor.
  - Popover with today and the week.
  - Rhythm settings.
  - Pause until date.
  - Grace banking.
  - Goal-met haptic and text.
  - Milestone cards.
  - Reduce Motion respected.
- **Out:** stats history (P22); widgets (P30); sprints (P21).
- **Acceptance:**
  - No screen or notification ever states that a streak or run was lost.
  - Pausing for a week keeps the run of weeks unchanged.
  - A missed day is covered by banked grace automatically.
  - Celebrations are suppressed when Reduce Motion is on, except a static message.

### P21. Writing sprints and Live Activity
- **Tier:** later. **Deps:** P19.
- **Goal:** Offer optional timed sprints (15/25/45 min) with a Live Activity on iPhone, shown in the Mac menu bar via macOS 26.
- **In:** start, stop and pause; words written in the sprint; Live Activity; end summary.
- **Out:** group or social sprints.
- **Acceptance:**
  - A sprint survives locking the phone and shows a countdown on the Lock Screen.
  - The end summary shows words and minutes.
  - Sprint minutes count toward active minutes.

### P22. Stats and history
- **Tier:** later. **Deps:** P19.
- **Goal:** Show history without judgement: a calendar heatmap of writing days, words per day and week, per-chapter totals, and lifetime totals.
- **In:** stats window or sheet; per-work and all-works views; CSV export.
- **Out:** comparisons with other users.
- **Acceptance:**
  - The heatmap distinguishes rest days from unplanned gaps by shape as well as colour.
  - Lifetime writing-day total is shown.
  - CSV export works.

### P23. Chapter version history and compare
- **Tier:** core v1. **Deps:** P04, backend versioning.
- **Goal:** Let writers browse automatic snapshots and named milestones of a chapter, compare any version with the current one, and restore safely (D28).
- **In:** automatic snapshots (hourly while editing, session end); "Mark this version"; history panel; inline diff; restore with a pre-restore snapshot; copy text.
- **Out:** whole-manuscript drafts (P24); diff of notes.
- **Acceptance:**
  - Editing for 2 hours yields at least 2 automatic versions.
  - A named version is listed by name.
  - Compare shows additions and deletions inline.
  - Restore is undoable via the automatic pre-restore snapshot.

### P24. Named drafts
- **Tier:** later. **Deps:** P23.
- **Goal:** "Save as Draft 2" freezes the whole manuscript, with notes and to-dos, as a read-only, browsable and exportable draft while writing continues (D29).
- **In:** create a draft; list drafts; open read-only; export a draft.
- **Out:** branching or merging.
- **Acceptance:**
  - After saving Draft 2 and editing Ch 1, Draft 2 still shows the old Ch 1.
  - A draft can be exported through the export pipeline.

### P25. Onboarding and first run
- **Tier:** core v1. **Deps:** P02/P03, P04, import pipeline.
- **Goal:** Get a new user writing within 60 seconds, with Google Doc import as the alternative path and three contextual tips (D33).
- **In:**
  - Welcome with "Start writing" and "Bring in a Google Doc".
  - Local-first, with a deferred account prompt.
  - Three one-time tips.
  - Help ▸ Open sample story.
  - The "never train on your writing" copy (D39).
- **Out:** import mapping itself (import researcher); tours.
- **Acceptance:**
  - Time from first launch to the first typed character is under 60 s in a usability test with the first user.
  - No account is required to write.
  - Each tip shows at most once and can be dismissed.
  - The sample story opens with highlighted world names.

### P26. Notifications and What's New
- **Tier:** core v1 (goal reminder and What's New); collaborator notifications arrive with P32. **Deps:** P20.
- **Goal:** Send only notifications the writer asked for, in a warm tone, with in-app-only What's New (D32).
- **In:**
  - Settings ▸ Notifications with per-category switches.
  - Contextual goal-reminder offer after three writing days.
  - Reminders only on planned writing days with the goal unmet.
  - What's New sheet and page.
- **Out:** marketing push; email digests.
- **Acceptance:**
  - A fresh install sends no notifications until the writer opts in.
  - No reminder fires on rest or paused days.
  - What's New appears once per qualifying update.

### P27. Accessibility and international baseline
- **Tier:** foundation (cross-cutting). **Deps:** none; applies to all UI pieces.
- **Goal:** Build in Dynamic Type, VoiceOver, keyboard access, non-colour cues, motion and contrast settings, and right-to-left and CJK text handling from the start (D34).
- **In:**
  - Accessibility checklist added to every UI intent's review.
  - VoiceOver rotor for mentions.
  - Right-to-left and bidirectional editor test document.
  - Locale-aware word counting.
- **Out:** localising the UI into other languages (later).
- **Acceptance:**
  - Each core screen is fully operable with VoiceOver and with keyboard only on Mac.
  - An Arabic and a Japanese test chapter render, count words or characters, and detect a matching entry name.
  - The largest Dynamic Type size causes no clipped controls.

### P28. Board view and Threads grid
- **Tier:** later. **Deps:** P05, P09, P12.
- **Goal:** Add two derived planning views: chapters as reorderable cards with synopsis and status, and a chapter × `thread`-entry grid filled from mentions and chips (D9, D18).
- **In:** board on Mac and iPhone; threads grid on Mac (iPhone read-only); adding a thread chip to a chapter.
- **Out:** timeline; beat templates (P33).
- **Acceptance:**
  - Reordering on the board reorders the sidebar.
  - The grid shows a filled cell when a chapter mentions a thread entry.
  - No data entry is required for either view to render.

### P29. Shared worlds across works
- **Tier:** later. **Deps:** P01, P08.
- **Goal:** Let a series or fandom share one World across several Works (D10).
- **In:** "Use the world from…" when creating a work; moving a work to another World; World list showing which works use it.
- **Out:** per-book selective inclusion; sharing a World with other people.
- **Acceptance:**
  - Two works sharing a World both highlight an entry created in either.
  - Detaching a work offers to copy the entries it mentions.

### P30. Widgets
- **Tier:** later. **Deps:** P17, P20.
- **Goal:** Home and Lock Screen widgets showing today's ring and offering one-tap capture or resume.
- **In:** small and medium home widget; lock-screen circular ring; tap targets for capture and resume.
- **Out:** interactive editing in widgets.
- **Acceptance:**
  - The widget ring updates within 15 minutes of writing.
  - Tapping capture opens the New Idea sheet.

### P31. "Names you've used" suggestions
- **Tier:** later. **Deps:** P09.
- **Goal:** List capitalised, non-dictionary words used three or more times that are not yet entries, at the bottom of the World list, never in-text (D15).
- **In:** suggestion list; Add; Ignore forever.
- **Out:** in-prose marking; AI extraction.
- **Acceptance:**
  - A name used three times appears in suggestions.
  - Sentence-initial ordinary words do not appear.
  - An ignored name never returns.

### P32. Share for feedback (web reader and comments)
- **Tier:** later (the first collaboration step). **Deps:** backend, client-tech web decision.
- **Goal:** Share a work or selected chapters as a private link. Beta readers read and comment in a browser with only a name, and comments return to the author's margin per chapter (D31).
- **In:**
  - Share sheet with link, expiry and revoke.
  - Web reader with comments on ranges.
  - Author comment inbox per chapter.
  - Resolve and reply.
  - Collaborator notification bundling.
- **Out:** editing or suggestions (P34); in-app "Shared with me" for app users (follow-up).
- **Acceptance:**
  - A reader with only the link can comment on a sentence.
  - The comment appears anchored in the author's Mac app within 1 minute.
  - Revoking the link blocks access immediately.
  - Comments survive edits around the anchored text.

### P33. Beat starters
- **Tier:** later. **Deps:** P06.
- **Goal:** Provide optional pre-filled to-do lists (for example a three-act checklist) that a writer can apply to a chapter or work, only on request.
- **In:** small built-in set; apply and remove.
- **Out:** forced templates; template marketplace.
- **Acceptance:**
  - Applying a starter adds to-dos only to the chosen chapter.
  - Nothing is applied by default.

### P34. Suggest-edits role and Shared with me
- **Tier:** stretch. **Deps:** P32.
- **Goal:** Invite a person with the app as Reader, Commenter or Suggester. Suggestions show as accept/reject. Shared works appear on a "Shared with me" shelf.
- **In:** roles; suggestion marks; shelf.
- **Out:** live co-editing.
- **Acceptance:**
  - A suggester's edit appears as a suggestion that the author can accept or reject.
  - A shared work appears on the invitee's shelf.

### P35. Apple Watch voice capture
- **Tier:** stretch. **Deps:** P18.
- **Goal:** One-tap voice idea from the wrist, landing in the Inbox.
- **In:** Watch app record button; complication; Smart Stack.
- **Out:** reading or editing on Watch.
- **Acceptance:**
  - Raising the wrist and tapping the complication starts recording.
  - The memo arrives in the Inbox with a transcript.

### P36. Timeline
- **Tier:** stretch. **Deps:** P08.
- **Goal:** Order entries and chapters by an optional in-world date line into a chronology view.
- **In:** optional "When" line; timeline view.
- **Out:** calendars or custom calendar systems.
- **Acceptance:**
  - Entries with a When line appear in order.
  - Entries without one do not appear and nothing prompts for one.

### P37. Resume where you left off
- **Tier:** core v1. **Deps:** P02/P03, P07, P19.
- **Goal:** Reopen at the exact chapter and caret, with a one-line "Last time" strip (D35).
- **In:** state restore per device; strip with last words written and to-dos waiting; dismiss.
- **Out:** cross-device caret handoff (later, via Handoff).
- **Acceptance:**
  - Relaunch restores the chapter and caret.
  - The strip shows last-session words and open to-do count, and hides after typing starts.

### P38. Backups page and export-everything button
- **Tier:** core v1. **Deps:** backend backups, export pipeline.
- **Goal:** Make safety visible: a Settings page listing recent backups and sync state, with one-click "Export everything" (D37).
- **In:** backups list with timestamps; restore entry point; export-all zip.
- **Out:** backup mechanics (backend); format fidelity (export researcher).
- **Acceptance:**
  - The page shows the time of the last backup.
  - Export everything produces a zip with every chapter, note and entry in at least Markdown.

### P39. Read mode
- **Tier:** later. **Deps:** P04.
- **Goal:** A paginated, book-styled read-only view of the whole manuscript, for reading your work back on Mac and iPhone (D38).
- **In:** continuous and paginated reading; themes; position memory.
- **Out:** e-reader app (Android stretch, separate).
- **Acceptance:**
  - The whole manuscript reads in chapter order with chapter titles.
  - Reading position is restored.

### P40. Subscription and entitlement UI
- **Tier:** later. **Deps:** pricing decision (Q2).
- **Goal:** Implement the pricing posture in D3: one subscription plus optional lifetime, and no lockout of writing, reading or export.
- **In:** paywall sheet; restore purchases; lapsed state.
- **Out:** AI add-on billing (AI researcher).
- **Acceptance:**
  - With a lapsed subscription the writer can still open, edit and export every work.
  - Purchase and restore work through the App Store.

---

## 3. Needs from other researchers

- **Editor engine:**
  - Overlay decorations: underlines that do not modify text and do not shift layout.
  - Hover and caret-in-range events.
  - Inline ghost text.
  - Accessible custom rotor.
  - Incremental paragraph-change notifications.
  - Right-to-left, bidirectional and CJK text.
  - Paste vs typed-input distinction for word counting.
  - Scene-break block.
- **Backend:**
  - Local-first before account.
  - Entries owned by a World.
  - Per-device sync state and last-backup timestamps.
  - Keep-both conflict policy.
  - Snapshot storage cadence for D28.
  - A tiny web reader with anonymous named commenters (P32).
- **Client tech:** whether a minimal web *reader* (not a writing app) is acceptable alongside native apps. I recommend yes, for beta readers.
- **AI:**
  - Confirm on-device speech transcription is not an "AI feature" for the hide-AI rule.
  - Keep AI entry points out of the Inbox, peek cards and entry pages until AI is enabled.
- **Import/export:**
  - Google Docs tabs map to chapters.
  - Chapter notes in Docs map to the panel where detectable.
  - Export must omit highlight decorations.
  - Export-everything zip for P38.

---

## 4. Open questions for the owner

1. **"Dropbox": inbox or Dropbox the service?** Default: an Inbox (D19). Dropbox-service backup or export can be added later if that was the meaning.
2. **Business model and price.**
   - Is this meant to be paid beyond the first user? If so, is ~$5–6/month or $40–50/year plus a lifetime option acceptable?
   - Default: free for the first user. When paid, one plan at that level, and a lapsed plan never locks writing or export.
3. **A small web reader for beta readers.** It conflicts mildly with native-only. Default: yes, read-and-comment only, as the first collaboration feature (P32).
4. **Fan fiction as a first-class audience.** This would mean shared fandom worlds early and AO3-friendly export. Default: design for it (World model in P01), but build shared-world UI after v1.
5. **Voice transcription with the AI switch off.** Default: on-device transcription is always available and not treated as AI.
6. **Daily streak vs weekly rhythm.** Default: weekly rhythm with rest days and grace (D24). Ask the first user directly whether she *wants* a daily streak.
7. **Wording of the "we never train on your writing" promise and privacy policy.** This is legal. Default: show the plain promise and have it reviewed before public launch.
8. **Launch languages for detection and word counting.** Default: English-first tuning, with right-to-left and CJK correctness built in but not tuned.
9. **Tone of celebrations: sound or no sound.** Default: haptic plus text; chime off; confetti off.

---

## 5. Sources

Labels are as cited above. "snippet" means only a search-result summary was seen, not the page itself.

**Writing apps**
- S1: https://www.literatureandlatte.com/scrivener/overview
- S1: https://apps.apple.com/us/app/scrivener-3/id1310686187 ($59.99)
- S1: https://tidbits.com/tag/literature-latte/
- S2: https://www.literatureandlatte.com/store/scrivener ; https://apps.apple.com/app/id972387337 ; https://forum.literatureandlatte.com/t/icloud-sync-in-future-for-ios/122694 ; https://www.literatureandlatte.com/blog/something-new ; https://forum.literatureandlatte.com/t/l-l-new-product/152462
- S3: https://ulysses.app/pricing/ ; https://reedsy.com/studio/resources/ulysses-writing-app-review ; https://rywalker.com/research/ulysses ; https://help.ulysses.app/goals
- S4: https://www.dabblewriter.com/docs/account-billing/plans-and-pricing ; https://toolradar.com/tools/dabble ; https://ca.trustpilot.com/review/dabblewriter.com
- S4b: https://reedsy.com/studio/resources/dabble-writing-review
- S5: https://blog.chapter.pub/livingwriter-review/
- S6: https://www.atticus.io ; https://makerstack.co/reviews/atticus-review/
- S7: https://www.novlr.org/pricing ; https://roadmap.novlr.org/changelog/a-new-look-and-a-big-upgrade ; https://help.novlr.org/en/article/what-are-writing-streaks-1unblr9/
- S8: https://apps.apple.com/app/id6800009917 ; https://ellipsus.com/plus
- S9: https://reedsy.com/studio/pricing/ ; https://www.builtwritten.com/blog/reedsy-studio-review ; https://litreactor.com/columns/the-9-best-writing-tools-for-2026/
- S10: https://ia.net/pricing ; https://9to5mac.com/2026/06/17/ia-writer-8-brings-liquid-glass-design-clear-icon-support-more/
- S11: https://rywalker.com/research/bear-app

**World and plotting tools**
- S19: https://www.novelcrafter.com/help/docs/codex/anatomy-codex-entry ; https://www.novelcrafter.com/help/docs/codex/codex-details
- S19c: https://www.novelcrafter.com/help/docs/codex/codex-types ; https://www.novelcrafter.com/help/docs/codex/codex-categories
- S20: https://www.novelcrafter.com/help/docs/codex/codex-tracking
- S20b: https://www.novelcrafter.com/help/docs/codex/aliases
- S21: https://www.novelcrafter.com/help/docs/codex/codex-mentions ; https://www.novelcrafter.com/features/codex
- S22: https://novelcrafter.com/pricing
- S23: https://sudowrite.com/pricing ; https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/what-is-story-bible/jmWepHcQdJetNrE991fjJC
- S23b (snippet): https://sudowrite.com/blog/your-outline-sucks-heres-how-to-use-sudowrite-beats-to-fix-it/
- S24: https://campfirewriting.com/pricing ; https://selfpublishing.com/campfire-writing-review/
- S25: https://www.automateed.com/world-anvil-pricing ; https://www.guideflow.com/blog/worldbuilding-software
- S25b (snippet): https://www.worldanvil.com/community/voting/suggestion/fbd7729d-a10a-4c11-83bb-6c341a0c8edd/view ; https://www.worldanvil.com/w/WorldAnvilCodex/a/custom-article-templates
- S26: https://www.legendkeeper.com/pricing
- S26b (snippet): https://legendkeeper.com/changelog/legendkeeper-0-15-2-1
- S27: https://plottr.com/pricing
- S27b (snippet): https://reedsy.com/blog/plottr-review/
- S28 (snippet): https://makerstack.co/reviews/novelcrafter-review/ ; https://dreamgen.com/blog/articles/novelcrafter-review
- S28b (titles only): https://feedback.novelcrafter.com/bug-reports/p/detection-issue-in-codex-entries ; https://feedback.novelcrafter.com/bug-reports/p/codex-enties-not-being-picked-up-in-story-beats-when-certain-characters-are-in-t
- S29 (snippet): https://www.novelcrafter.com/help/docs/plan/planning-with-the-matrix
- S29b (title only): https://feedback.novelcrafter.com/feedback/p/selectively-include-series-codex-entries-in-novels
- S30: https://www.literatureandlatte.com/blog/use-auto-complete-to-quickly-type-character-names-place-names-and-more
- S31: https://forum.literatureandlatte.com/t/is-there-a-way-to-have-character-names-auto-highlighted-after-you-type-them/121936
- S32 (snippet): https://www.dabblewriter.com/features/text-highlighting
- S33: https://community.obsidian.md/plugins/virtual-linker ; https://community.obsidian.md/plugins/longform

**Writer sentiment, AI, data loss and feedback**
- S40: https://arxiv.org/html/2506.18706v1
- S41: https://bookriot.com/nanowrimo-gets-backlash-after-defending-the-use-of-ai/
- S42: https://fanlore.org/wiki/AO3,_AI_and_scraping ; https://next.fanlore.org/wiki/Theft_of_Fanworks_Perpetrated_by_nyuuzyou ; https://blog.fileverse.io/google-docs-alternative-fanfiction-writers/ (vendor)
- S43: https://forum.literatureandlatte.com/t/scrivener-failed-to-sync-between-desktop-and-ios-and-now-ive-lost-a-whole-days-worth-of-writing/134719
- S44: https://mythicscribes.com/community/threads/can-google-docs-handle-novels-now.18955 (2017) ; https://www.techradar.com/computing/software/forget-all-the-fancy-writing-apps-i-wrote-a-novel-in-google-docs-and-it-had-everything-i-needed
- S44b: fan-fiction beta-reading snippets via Ellipsus and Fanlore search results (not fetched)
- S45 (snippet): https://www.goodreads.com/topic/show/12072078-beta-reader-venting ; https://thebookdesigner.com/managing-the-beta-reading-process/

**Goals, motivation and NaNoWriMo**
- S46: https://help.4thewords.com/getting-started/how-4thewords-works ; https://buttondown.com/ada-hoffmann/archive/games-and-structure
- S47: https://blog.duolingo.com/duolingo-streak-research/
- S47b: https://www.androidauthority.com/reasons-give-up-duolingo-streak-3543009
- S48: https://www.colorado.edu/business/faculty-research/2023/04/19/or-track-how-broken-streaks-affect-consumer-decisions ; https://www.psychologytoday.com/us/blog/ulterior-motives/202306/how-broken-streaks-sap-motivation
- S49: https://chibe.upenn.edu/news/bbc-how-emergency-reserves-can-help-you-stick-to-your-goals/
- S50: https://lithub.com/nanowrimo-is-shutting-down/ ; https://techcrunch.com/2025/04/01/nanowrimo-shut-down-after-ai-content-moderation-scandals ; https://publishersweekly.com/pw/print/20250407/97466-nanowrimo-nonprofit-shutters.html
- S50b: https://thewritepractice.com/alternatives-to-nanowrimo/ ; https://novela.so/en/blog/life-after-nanowrimo ; https://www.goodreads.com/author_blog_posts/26198750-nanowrimo-to-novel-november-a-new-chapter-for-the-write-in
- S56: https://help.dabblewriter.com/en/articles/9584974-writing-goals-with-deadlines
- S56b: https://www.dabblewriter.com/docs/goals-progress/set-a-word-count-goal
- S56c: https://www.dabblewriter.com/docs/goals-progress/stats-and-streaks
- S56d: https://dabble.featureupvote.com/suggestions/2296/comment/67157
- S57: https://forum.literatureandlatte.com/t/allow-negatives-off-but-writing-history-word-count-still-turns-negative/131037 ; https://forum.literatureandlatte.com/t/are-negative-session-targets-possible/122343
- S57b: https://forum.literatureandlatte.com/t/feature-request-revision-targets/42636
- S58: https://pacemaker.press
- S59: https://www.imore.com/health-fitness/apple-watch/how-to-pause-activity-streaks-in-watchos-11 ; https://www.macrumors.com/2024/06/18/watchos-11-custom-activity-goals-different-days

**Apple platforms and Google Docs**
- S51: https://www.idownloadblog.com/?p=1041384 ; https://docs.getdrafts.com/docs/extensions/applewatch
- S52: https://www.apple.com/qa/newsroom/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/ ; https://9to5mac.com/2025/06/13/live-activities-are-coming-to-ipad-and-mac-heres-how-theyll-work/
- S53: https://apps.apple.com/app/id1033342465
- S54: https://whispermemos.com/features/start-recording/action-button
- S55: https://developer.apple.com/videos/play/wwdc2025/277/ ; https://blog.addpipe.com/apple-speechanalyzer-api/
- S55b: https://developer.apple.com/documentation/speech/dictationtranscriber
- S60: https://workspaceupdates.googleblog.com/2024/10/tabs-in-google-docs.html ; https://www.online-tech-tips.com/document-tabs-in-google-docs-will-help-you-better-organize-information/

**Research gaps (not verified)**
- Direct Reddit threads were mostly unreachable (403), so writer sentiment leans on forums, reviews and one survey.
- Not verified this session:
  - Notion and Obsidian writer complaints
  - World Anvil official pricing
  - Exact Dabble prices
  - Pacemaker's catch-up strategies
  - iA Writer goals
  - Whether Google Docs tabs fixed long-document lag
  - Novelcrafter's handling of possessives (test in the app if it matters)


---

# Verification addendum (2026-12-03)

A second pass re-checked the claims this report left unverified. Where a row below corrects the text above, the row wins.


Checked 2026-12-03. Vendor pages were used where they could be fetched. "Secondary" means a dated review or aggregator, not the vendor. Reddit (old.reddit.com) was blocked, and World Anvil's pricing page, the LivingWriter help centre and the OpenDyslexic site all returned 403.

## Claims

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 1 | §0: "Novelcrafter is the only writing app that auto-detects world names in the manuscript." Also D1: "Novelcrafter is effectively the only manuscript tool that underlines world names across the text" | CORRECTED | Novelcrafter's automatic underlining with a mentions heatmap is still the closest match, but it is not the only app that detects names. (a) **LivingWriter** recognises element names and alternative names as you type, offers to "tag them and activate the tracking", and has "Link All Mentions", which links every existing reference across the manuscript in one step. An "Appears In" section counts the mentions and jumps to each one. Matching is exact: "even small differences in spelling, capitalization... can prevent the system from recognizing the element". The docs do not describe any visual highlight. (b) **Sudowrite** underlines Story Bible elements it detects (changelog, 30 Apr 2025), but only in the Draft tool. A request for the same underlining in the chapter text (Jun 2025, 76 votes) is still open. (c) **LegendKeeper**, a world wiki rather than a manuscript tool, has had an inline autolinker since 0.14 that "detects link candidates in real-time". It underlines the first match, prefers the longest match, works with aliases (0.15.3) and handles diacritics (0.16.4.6). (d) **World Anvil** has a bulk article autolinker based on titles, which users say misses first names and alternate names. | https://guides.livingwriter.com/product-documentation/mobile-app-guide/editor/elements.md ; https://blog.chapter.pub/livingwriter-review/ ; https://feedback.sudowrite.com/changelog/mag-story-bible-detection-and-visibility-update ; https://feedback.sudowrite.com/p/highlight-items-from-the-story-bible-in-the-chapters ; https://legendkeeper.com/changelog/legendkeeper-0-14-0-0 ; https://www.worldanvil.com/community/voting/suggestion/7f978689-ec9c-462f-8a00-034abaeb4ad7/view | The positioning in architecture Product principle 2 and intents 021–025 still stands, but the copy must change. See "Decisions at risk". |
| 2 | §0: Novelcrafter "is browser-based" | CONFIRMED | Novelcrafter is online-only. The FAQ (updated Jan 2025) says it needs an internet connection and has "no ETA" for offline use. On the feedback board, offline mode is marked "planned", and a staff reply puts it "a couple more years" away. There is no official native or desktop app; the only Mac listing is an unaffiliated WebCatalog wrapper. | https://novelcrafter.com/help/faq/general/can-i-use-nc-in-ofline-mode ; https://feedback.novelcrafter.com/feedback/p/ability-to-use-editor-while-offline | None |
| 3 | §0: Novelcrafter is "AI-centred" | CORRECTED (nuance) | Novelcrafter's Scribe tier ($4/month) has the Codex but no AI features: no BYOK, summaries, extraction or chat. So a non-AI Novelcrafter with name detection exists at $4/month. | https://www.novelcrafter.com/pricing | Copy only. Compete on native, offline and no forms, not on "no AI". |
| 4 | D14.2: "Novelcrafter handles regular plurals but not possessives [V:S20]" | CORRECTED | Plurals: Novelcrafter matches common plural forms for English-variant novels only, and irregular plurals ("Wolves") must be added as aliases, which is the same rule as ours. Possessives: the docs say **nothing**, so "not possessives" is unsupported. Word-boundary matching would normally catch "Mara's" anyway. To confirm, test it in the app. | https://www.novelcrafter.com/help/docs/codex/codex-tracking | None. Intent 022 keeps possessives in scope; just drop "Novelcrafter doesn't" as a selling point. |
| 5 | D14.3: "Novelcrafter makes this a manual per-entry checkbox... Doing it automatically is our improvement" | CONFIRMED | Matching is case-insensitive by default, with a per-entry "Case-sensitive matching" toggle that the docs recommend for "Will", "May" and "River". Novelcrafter **also already has a per-entry Exclusions list** (comma-separated phrases), so D14.6 exclusions are parity, not novelty. Automatic case-sensitivity for dictionary words and per-occurrence "not a mention" remain unique as far as I found. | https://www.novelcrafter.com/help/docs/codex/codex-tracking ; https://www.novelcrafter.com/help/docs/codex/aliases | None |
| 6 | D1: "Scrivener only offers a manual auto-complete list and no highlighting" | CONFIRMED | No name highlighting was added up to 3.5.2 (Dec 2025). Linguistic Focus highlights parts of speech, not names. | https://www.literatureandlatte.com/scrivener/release-notes ; https://apps.apple.com/us/app/scrivener-3/id1310686187 | None |
| 7 | D1: "Dabble has manual highlighting only [V-snippet:S32]" | CORRECTED | Dabble now has **@-mentions**: you type @, pick a character, scene or note, and a link is inserted. Renaming the target updates every mention. Nothing is detected automatically and there are no aliases. | https://www.dabblewriter.com/docs/planning-story-notes/mentions | None. It is an explicit-link model, the one D8 rejected for prose. |
| 8 | Prompt item 2: Campfire, Ulysses, Plottr, Ellipsus, Obsidian, Notion | CONFIRMED (no auto-detection found) / partly STILL UNVERIFIED | **Campfire** links names to character sheets by tagging (reviews describe hover profiles), and no source shows automatic detection. **Obsidian**: plugins such as Virtual Linker, Autolink keywords and Creative Writer do auto-link, but these are plugins. **Ulysses, Plottr, Ellipsus, Notion**: no evidence of detection, though these were not searched individually. | https://campfirewriting.com/word-processor ; https://kindlepreneur.com/campfire-write-review/ ; https://community.obsidian.md/plugins/creative-writer | None |
| 9 | D8: "*Rejected:* requiring `[[ ]]` in prose, as in Obsidian or LegendKeeper `@`" | CORRECTED | LegendKeeper has both @-mentions and an inline autolinker that suggests links in real time (see row 1). | https://legendkeeper.com/changelog/legendkeeper-0-14-0-0 ; https://legendkeeper.com/changelog/legendkeeper-0-15-3-0 | None for the decision. It is prior art worth borrowing: only the first occurrence is underlined (0.14.0.1), which supports D13's "first mention per paragraph" option. |
| 10 | D3: "The non-AI market clusters around $4–8/month or $40–60/year" | CORRECTED | That range holds only for the cheapest tiers and note apps: Ulysses $39.99/yr, Bear $39.99/yr, Novelcrafter Scribe about $40/yr, World Anvil Master $58/yr, Plottr $60/yr and Ellipsus $6/month. Dedicated novel apps cost more: 4thewords Member $8/month (about $72/yr), Novlr Starter $96/yr, Campfire $12/month, LivingWriter Pro $149/yr, and Dabble Writer $180/yr (Author $276/yr). Literature & Latte itself says writing-app subscriptions "generally cost between $50 and $120 per year". Better wording: "entry tiers sit at $40–60/year; full novel-writing apps cost $72–280/year." | See the price table below ; https://www.literatureandlatte.com/why-cant-you-pay-once-for-everything | D3, and the held subscriptions proposal. $40–50/yr sits at the floor of the market, which is fine for a light app, but the owner should know there is room to price higher. No intent changes. |
| 11 | D3: "Products priced at $12–20 draw complaints: Campfire Standard $12 [V:S24], LivingWriter $19.99 after roughly doubling [V:S5]" | CONFIRMED (prices) | Campfire Standard is $12/month, shown as discounted from $19. LivingWriter Pro is $19.99/month or $149/yr, and Pro + AI is $29.99/month or $199/yr (secondary source, checked 1 Nov 2026). No complaint threads were re-verified. | https://www.campfirewriting.com/pricing ; https://blog.chapter.pub/livingwriter-review/ | None |
| 12 | D3: "Lifetime options are common (Dabble, Novlr, Plottr, Campfire, Ellipsus)" | CONFIRMED | Dabble lifetime is $699 (Author) or $899 (Bestseller). Novlr lifetime is $499, Plottr $150, $599 or $649, and Ellipsus $99 (its Plus plan is also rent-to-own: $6/month for 24 months). Campfire has a Lifetime tab, but its price was not captured. 4thewords has a Lifetime Pro at $599. **LivingWriter has no lifetime option now.** | https://www.dabblewriter.com/pricing ; https://www.novlr.org/pricing ; https://plottr.com/pricing/ ; https://ellipsus.com/plus ; https://4thewords.com/pricing | None |
| 13 | D3: "Ulysses users resent losing write access when they stop paying" | CONFIRMED (mechanism) | When a Ulysses subscription lapses, the app becomes read-only: you can read and export but not edit or create. The resentment itself was not re-verified. | https://help.ulysses.app/what-happens-if-i-cancel-my-subscription | None. It supports the D3 lapse rule (intent for entitlements / held subscriptions proposal). |
| 14 | D1: "43% of surveyed fan-fiction writers oppose more AI, and 45.5% of writers use none [V:S40]" | CORRECTED | Source: Alfassi et al., "Fanfiction in the Age of AI", arXiv 2506.18706 (June 2025), accepted by *Int. J. of Human–Computer Interaction*. Recruited via email lists, Dreamwidth, fan-convention Discords and social media, **May–July 2024**, n=157. The 43% is **all respondents, readers and writers together (67/156)**, who "opposed the increased integration of AI" (Q44). Of those 67, 56 were writers. The 45.5% is **fan-fiction writers (41/90)** who "do not use AI at all" (Q43). Suggested wording: "In a 2024 survey of 157 fan-fiction readers and writers, 43% opposed more AI in fan fiction, and 45.5% of the writers used none." It is a small convenience sample. | https://arxiv.org/html/2506.18706v1 | Wording only. D1 stands. |
| 15 | Additional AI-attitude data (prompt item 4) | CONFIRMED | (a) Gotham Ghostwriters survey reported by Publishers Weekly (Nov 2025): only 42% of 291 fiction authors use AI even sometimes, and 11% use it for publishable text. Non-users were "nearly unanimous" in their dislike. (b) Ellipsus: "We will not include generative AI in Ellipsus" and "We will not train generative AI models on your work". (c) NaNoWriMo's AI statement (Sept 2024) called criticism of AI "classist and ableist", and Daniel José Older resigned from its Writers Board (Book Riot, 5 Sep 2024). TechCrunch also names Maureen Johnson. (d) AO3 scraping is already cited (S42). | https://www.publishersweekly.com/pw/print/20251110/99019-new-report-examines-writers-attitudes-toward-ai.html ; https://ellipsus.com/plus ; https://bookriot.com/nanowrimo-gets-backlash-after-defending-the-use-of-ai/ | Strengthens Product principle 3 and intent 042 (AI hidden by default). No change. |
| 16 | D1: "NaNoWriMo's 2024 AI stance led to board resignations and preceded its 2025 closure" | CONFIRMED | NaNoWriMo announced its closure on Monday 31 Mar 2025 (TechCrunch, 1 Apr 2025). The stated cause was long-standing financial trouble, and the organisation said the AI and moderation controversies "did not help" but were not the direct cause. | https://techcrunch.com/2025/04/01/nanowrimo-shut-down-after-ai-content-moderation-scandals | None. Do not imply that AI caused the closure. |
| 17 | D22: "NaNoWriMo's successors moved toward flexible goals [V:S50b]" | CORRECTED | The largest successor, **Novel November** (run by ProWritingAid, an AI-writing-tool company), kept the 50,000-words-in-30-days format, with about 70,000 writers in 2025 (secondary). Other successors vary: Dabble's 60-Day Novel Challenge, Reedsy Novel Sprint, StoryADay, and NaNo 2.0, which is volunteer-run with Chris Baty. | https://indieauthormagazine.com/prowritingaids-novnov-steps-in-where-nanowrimo-left-off/ ; https://janefriedman.com/goodbye-nanowrimo-hello-novel-november/ ; https://nicholasrossis.me/2025/09/29/nanowrimo-is-out-welcome-novel-november/ | Intent 038. Keep "no fixed preset as default", but justify it with streak research (rows 20–21), not with the successors. Consider a one-tap "50k in November" deadline template, since the November ritual survives. |
| 18 | D25: "4thewords' game frame is liked by gamers but criticised..." (prompt item 6: current state) | CONFIRMED (operating) | 4thewords is active. It ran Write Fest 2026 (1 Nov–8 Dec) and offers a new Mac/Windows/Linux desktop app, a Chrome extension and a Classroom feature. Prices: Free, Member $8/month, Pro $12/month, Lifetime Pro $599. | https://4thewords.com/ ; https://4thewords.com/pricing | None |
| 19 | D22: "Pacemaker adaptive schedules [V:S58]"; Research gaps: "Pacemaker's catch-up strategies" | STILL UNVERIFIED (partly confirmed) | The vendor page confirms that schedules adjust automatically around planned unavailability, that workload strategies can be customised, and that "streaks respect planned days off". It does **not** document what happens after an unplanned missed day. One user blog says the next morning's target updates after logging, which suggests redistribution. | https://pacemaker.press ; https://lydianetzer.substack.com/p/week-6-contact-with-the-enemy/comments | None. Intent 038 specifies silent re-spread on its own merits. |
| 20 | D24: Silverman and Barasch (JCR 2023, seven studies) on broken streaks | CONFIRMED | Making people aware that a streak broke reduces their later engagement. The authors advise apps not to highlight broken streaks, and people valued having a streak repaired. | https://knowledge.insead.edu/marketing/consumer-streaks-are-motivating-key-keeping-them-alive ; https://www.psychologytoday.com/us/blog/ulterior-motives/202306/how-broken-streaks-sap-motivation | None |
| 21 | D24: "Duolingo's own data shows streak freezes help retention" | CONFIRMED | Duolingo blog, 13 May 2024: letting learners hold up to 2 streak freezes raised daily active learners by 0.38%. The post also says a little "slack" motivates better than strict rules. Anxiety reports are practitioner opinion (Yu-kai Chou) and a 2026 essay, not controlled studies. | https://blog.duolingo.com/duolingo-streak-research/ ; https://networkcultures.org/blog/2026/01/19/baby-please-dont-break-the-streak/ | None. Supports intent 038's grace of up to 2 days. |
| 22 | D20: an App Intent "New Idea" "brings Shortcuts, Siri, the Action button and a Control Center / Lock Screen control almost for free" | CORRECTED | Shortcuts and Siri do come from App Shortcuts. A Control Center or Lock Screen control needs a **ControlWidget** in a widget extension that wraps the intent, and the Action button can run a control or a shortcut. Recording **voice** from the Action button is not free. `AudioRecordingIntent` requires a Live Activity for the whole recording, otherwise recording stops. Developer-forum reports show that starting cold from the background or Lock Screen fails ("Target is not foreground"; `AVAudioSession.setActive()` failing on the Lock Screen in iOS 26). The working pattern is to open the app in the foreground, or start the session in the foreground first. The Action button exists only on newer iPhones (15 Pro and later; from memory, not re-checked). | https://developer.apple.com/documentation/appintents/audiorecordingintent ; https://developer.apple.com/forums/thread/815725 ; https://developer.apple.com/forums/thread/836958 ; https://www.idownloadblog.com/?p=1041384 | **Intents 036 and 037.** See "Decisions at risk". |
| 23 | D26/P21: Live Activity "which also appears in the Mac menu bar via macOS 26 [V:S52]" | CONFIRMED with limit | macOS 26 shows a **paired iPhone's** Live Activities in the Mac menu bar, and clicking one opens the app through iPhone Mirroring. A sprint started on the Mac does not produce a Mac Live Activity. | https://www.idownloadblog.com/?p=1041384 ; https://9to5mac.com/2025/06/13/live-activities-are-coming-to-ipad-and-mac-heres-how-theyll-work/ | Intent 057: reword the acceptance to say the iPhone's sprint shows in the menu bar when that iPhone is nearby. A Mac-started sprint needs its own menu-bar extra (which intent 036 already adds). |
| 24 | Prompt item 8: Control Center controls on Mac | CONFIRMED | macOS 26 opens the Controls API to third-party Mac apps, and controls can be dragged into the menu bar. An iPhone app's controls also appear on the Mac. | https://www.idownloadblog.com/2025/06/11/apple-macos-tahoe-control-center-customizable-controls-third-party-mac-iphone-apps/ ; https://www.macstories.net/stories/mystery-solved-why-third-party-apps-vanished-from-the-macs-control-center/ | Optional for intent 036: one shared ControlWidget gives a Mac Control Center or menu-bar capture button alongside the hotkey. |
| 25 | Prompt item 8: interactive widgets on Mac; Lock Screen widgets | STILL UNVERIFIED (this session) | From memory: interactive widgets (Button or Toggle backed by an App Intent) arrived with iOS 17 and macOS 14, and Lock Screen accessory widgets with iOS 16. The Apple doc page did not render. | https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities | None expected (intent 058) |
| 26 | D5/D11: Docs allows "up to three levels of nested tabs" and "Docs mobile cannot even create tabs [V:S60]" | CONFIRMED (3 levels) / STILL UNVERIFIED (mobile) | Google's help page confirms nesting up to 3 levels. Sources conflict on mobile creation: Android Authority (Feb 2025) says it is web-only, while later blogs say Android and iOS can add tabs. | https://support.google.com/docs/answer/15499791 ; https://www.androidauthority.com/google-docs-tabs-3488865/ | None. Drop "Docs mobile cannot create tabs" as a selling point until it is checked. |
| 27 | §5 Research gaps: "World Anvil official pricing" (table: "about $4.50–12 per month; sources conflict") | STILL UNVERIFIED (official) / secondary | The official page returned 403. Kindlepreneur (updated 27 Mar 2026) lists Master at $6.50/month or $58/yr, Grandmaster at $12/month or $105/yr, and Sage at $300/yr. World Anvil's own help page says Journeyman is deprecated. | https://kindlepreneur.com/world-anvil/ ; https://www.worldanvil.com/learn/account/list-features | None |
| 28 | §5 Research gaps: "Exact Dabble prices" (table: "about $23/month for Author; lifetime $699–899") | CONFIRMED | From the vendor, billed annually: Writer $15/month ($180/yr), Author $23/month ($276/yr), Bestseller $39/month ($468/yr). Lifetime is $699 (Author) or $899 (Bestseller). | https://www.dabblewriter.com/pricing | None |
| 29 | §5 Research gaps: "iA Writer goals" | STILL UNVERIFIED | Not searched. Relevant finding: iA Writer 8.x **tracks authorship**, marking pasted text and highlighting AI-generated text. That is prior art for the provenance `origin` mark (intent 008, intent 065). | https://apps.apple.com/us/app/ia-writer/id775737590 | None. Cite it in intent 065 as prior art. |
| 30 | D33/D34: OpenDyslexic under "SIL Open Font License [A]" | STILL UNVERIFIED | The site returned 403. From memory it is SIL OFL 1.1, which fits the no-GPL licence rule. | — | Intent 020: check the licence file when bundling. |
| 31 | D2/S43: Scrivener iOS plus Dropbox loss "as recently as March 2026"; prompt item 5: sentiment | CONFIRMED (sentiment, secondary) | Reasons to stay in Docs: simplicity, free, auto-save to the cloud, every device, collaboration (TechRadar; Goodreads author blogs). Its weaknesses: reordering scenes, and no publish-ready output. World Anvil complexity: "sharp learning curve", "too many pricing tiers" (Kindlepreneur, Mar 2026); a Feb 2026 Trustpilot review calls its changes "overcomplicated and overwhelming". Campfire is called easier but "can get unwieldy" and its pricing "overwhelming". Subscription fatigue: reviewers praise Scrivener's one-time fee "in a world where everything is subscription"; complaints about per-platform licences. Reddit was unreachable, and the S43 thread was not re-fetched. | https://www.techradar.com/computing/software/forget-all-the-fancy-writing-apps-i-wrote-a-novel-in-google-docs-and-it-had-everything-i-needed ; https://kindlepreneur.com/world-anvil/ ; https://ca.trustpilot.com/review/worldanvil.com ; https://kindlepreneur.com/campfire-vs-world-anvil/ ; https://sourceforge.net/software/product/Scrivener | None |

### Price table (one row each, checked 2026-12-03)

| App | Current price (USD) | Source |
|---|---|---|
| Scrivener 3 | Mac $59.99 one-time (Mac App Store, v3.5.2 Dec 2025); iOS $23.99 | apps.apple.com/us/app/scrivener-3/id1310686187 ; literatureandlatte.com/store/scrivener |
| Ulysses | $5.99/month or $39.99/year; read-only plus export on lapse | ulysses.app/pricing ; help.ulysses.app |
| Dabble | Writer $15, Author $23, Bestseller $39 per month billed annually ($180/$276/$468); lifetime $699 (Author) or $899 (Bestseller) | dabblewriter.com/pricing |
| LivingWriter | Free; Pro $19.99/month or $149/yr; Pro + AI $29.99/month or $199/yr; no lifetime (secondary, checked 1 Nov 2026) | blog.chapter.pub/livingwriter-review |
| Novelcrafter | Scribe $4 (no AI), Hobbyist $8, Artisan $14, Specialist $20 per month; annual billing gives 2 months off | novelcrafter.com/pricing |
| Campfire | Free with limits; Standard $12/month (shown as discounted from $19); annual and lifetime tabs exist, amounts not captured | campfirewriting.com/pricing |
| World Anvil | Master $6.50/month or $58/yr; Grandmaster $12/month or $105/yr; Sage $300/yr (secondary, Mar 2026) | kindlepreneur.com/world-anvil |
| Atticus | $147 one-time | atticus.io |
| Plottr | $60/yr or $150 lifetime; Pro $9.99/month, $99/yr or $599 lifetime; Pro + Community $14.99/month, $129/yr or $649 lifetime | plottr.com/pricing |
| Novlr | Free; Starter $8/month and Studio $16/month, both billed yearly; lifetime Studio $499 | novlr.org/pricing |
| Ellipsus | Free; Plus $6/month (rent-to-own over 24 months, $144 total), 2 × $60 annual, or $99 one-time | ellipsus.com/plus |
| 4thewords | Free; Member $8/month; Pro $12/month (yearly saves $24); Lifetime Pro $599 | 4thewords.com/pricing |
| iA Writer | Mac $49.99 one-time; Windows $39.99; iOS sold separately | ia.net/pricing |
| Bear | Pro $3.99/month or $39.99/year | bear.app/faq/features-and-price-of-bear-pro |
| Sudowrite | $10, $22 or $44 per month (yearly saves "up to 50%") | sudowrite.com/pricing |
| LegendKeeper | $9/month or $90/year; no lifetime | legendkeeper.com/pricing |

## Decisions at risk

1. **Positioning copy: "the only app that detects names" (§0, D1; architecture Product principle 2; intents 021–025; any launch copy in intent 017).** This is false as written: LivingWriter tags names as you type and can link all mentions in bulk, and LegendKeeper autolinks in real time. **Recommended change:** reword to "Novelcrafter and LivingWriter detect names; only Carrel does it natively and offline, with no forms, no markup written into the prose, and automatic handling of common-word names." The real gap is now *native Apple + offline + light entries + no markup in the prose*, not detection itself. The build plan does not change. Intent 022 should treat Novelcrafter's exclusions list and LegendKeeper's first-occurrence underline as parity baselines. Novelcrafter (online-only) and LivingWriter (exact case match, links written into the text) still leave the "native, forgiving matching, clean prose" position open.
2. **iPhone voice capture from the Action button (intent 036, intent 037, product P17 acceptance "starts recording within 1 s").** Recording audio in the background from the Action button requires `AudioRecordingIntent` plus a mandatory Live Activity, and developer reports show it failing from a cold start or the Lock Screen on iOS 26. **Recommended change:** in intent 037, make the voice App Intent open the app in the foreground on its record sheet (`openAppWhenRun`) as the baseline. Treat true background or Lock Screen recording through `AudioRecordingIntent` plus a Live Activity as a stretch, behind a small spike. Intent 036 should list the ControlWidget extension explicitly, and note that the Action button exists only on newer iPhones.
3. **Sprint Live Activity on Mac (intent 057).** It appears in the Mac menu bar only as the paired iPhone's activity. **Recommended change:** reword the scope and acceptance to "an iPhone sprint shows in the Mac menu bar when the iPhone is paired". A Mac-started sprint shows its timer in the existing menu-bar extra.
4. **Pricing posture (D3 / the held subscriptions proposal): minor.** The "$40–60/year cluster" covers only entry tiers; full novel apps charge $72–280/year. No intent changes. Tell the owner that $40–50/year is the floor of the market, not its middle.

## Searches used

28 of 40 WebSearch calls (all standard mode). About 45 page fetches. Blocked: old.reddit.com, worldanvil.com/pricing, livingwriter.zendesk.com, opendyslexic.org, the psf.lt Reddit mirror.
