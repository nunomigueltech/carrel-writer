> Research input, written 2026-12-03 by one of five independent researchers. Where it disagrees with `docs/architecture.md` or with an intent, those win. Its own proposed-intent IDs are cited from intents as `ai <ID>`.

# Carrel Writer: AI features research and recommendations

Date: 2026-12-03. Scope: AI models and costs, opt-in architecture, ideation, coworking, grammar and critique, human-authorship provenance, AI art, voice capture, safety and trust.

**How claims are marked.** **[V]** means verified against the source given (most are primary vendor pages fetched on 2026-12-03). **[V2]** means verified only from a secondary source. **[A]** means assumed or my own inference.

**Limits of this research.** The web-search budget ran out before a few checks were done. The gaps are listed in Sources § Gaps and are folded into the model bake-off intent (AI-05).

---

## 0. Summary of the recommendation

- **One gateway, one main model.** All cloud AI goes through the backend's thin proxy to **Claude Haiku 5.5** ($0.10 in / $0.50 out per million tokens, $0.01 cached read, 1M-token context). Hosting is **AWS** (Bedrock, or Anthropic's own platform on AWS), with zero data retention (ZDR). **Claude Sonnet 5.5** is used only for an opt-in "deep read" critique of the whole manuscript. The routing table lives on the server, so models can be swapped without an app update.
- **The owner's "Amazon Ergo" is real but the wrong tool.** It launched on 2026-12-01 and is a reasoning model built for coding and agent work. It always reasons, and independent tests measured about 17 s before the first answer token. Not for fast inline help.
- **The AI never writes the book.** Every AI output is a question, an option, a note or an editor's comment, kept in a separate layer of notes and margins. Nothing AI-written goes into manuscript prose unless the author puts it there deliberately, and even then it stays marked as AI.
- **Every character records who wrote it,** from the first version of the editor, whether AI is on or off. That record drives the visual marking of AI text and a "Human-authored record" export that maps onto KDP's and the Authors Guild's categories.
- **Some things are not AI and work with AI off:** spelling (system spellchecker plus the world dictionary), on-device dictation, and inbox capture. They are labelled plainly and never use the word "AI".
- **AI art is cut from v1.** At most, a later stretch intent presents Apple's own Image Playground sheet for private reference images, and AI images are never offered for covers. Fantasy maps use non-AI tools.
- **Cost.** A typical active author costs about **$0.30–0.60 a month** in model fees, and a heavy author about **$2–3** [A, from the stated usage assumptions]. Recommended posture: an included allowance with a hard monthly cap, enforced by the proxy. No bring-your-own-key in v1.

---

## 1. Decisions

### D1. The routing table: Claude Haiku 5.5 is the main model, Sonnet 5.5 only for the full-manuscript deep read
**Decision.** Every v1 cloud AI feature uses Claude Haiku 5.5 at low effort. The opt-in "deep read" of a whole manuscript uses Claude Sonnet 5.5.

**Reasoning.**
- **Price.** Haiku 5.5 costs $0.10 in / $0.50 out per million tokens for prompts up to 100K tokens, with a $0.01 cached read and a 1M-token context [V, Anthropic pricing]. That is the cheapest price for a model of its class among those checked. It ties with OpenAI gpt-6-luna ($0.10 / $0.01 / $0.50) [V].
- **Caching.** A cache read costs 10% of normal input, and a prefix as short as 512 tokens can be cached [V, Claude API reference]. Coworking and ideation resend the same world digest dozens of times per session, so caching matters most there.
- **Speed.** Thinking can be turned off on Haiku 5.5 at effort `high` or below [V, Claude API reference], which keeps latency down for inline notes. Artificial Analysis lists a 189 s time to first token at *max* effort [V], so low effort or thinking off is mandatory for interactive features.
- **Sonnet 5.5** costs $2 / $10 with a $0.10 cached read and 1M context [V]. Use it only where a whole manuscript (about 120K tokens) is read in one pass.
- **Writing quality is unverified for every candidate.** No current creative-writing leaderboard scores could be retrieved. That is why intent AI-05 is a bake-off: ~30 real prompts from the first user's project, run before the routing table is locked.

**Rejected.**
- **Amazon Ergo-1.0** ($1 / $3). It always reasons, and Artificial Analysis measured a 17.1 s time to the first answer token [V]. Built for coding and agents.
- **Nova Micro** ($0.035 / $0.14) [V]. Cheaper, but text-only, a 128K context, and no evidence of creative-writing quality. Fine for classification, but a second model would also split the prompt cache.
- **Nova 2 Lite.** About $0.30 / $2.50 [V2]. More expensive than Haiku 5.5 on output.
- **Gemini 3.1 Flash-Lite** ($0.25 / $1.50) and **Gemini 3.8 Flash** ($0.75 / $3.75, doubling on 2027-01-01) [V].
- **gpt-5-nano and gpt-6-luna.** A viable alternative, and kept as a bake-off contender. Rejected for now because it would mean a second vendor contract and no AWS-native route.
- **Open-weight models on Groq or Cerebras.** Very fast, but low intelligence scores (gpt-oss-120b scores 4 on the Artificial Analysis index) and unclear data-retention terms on some hosts [V].

**What would change my mind.**
- The bake-off ranks gpt-6-luna or Nova 2 Lite clearly above Haiku for questions and critique at the same cost.
- Anthropic's policy refusals hit the first user's own manuscripts often (see D6).
- Haiku 5.5 is not available on the chosen AWS route (see D2).

### D2. One gateway: the backend's proxy calls one provider account on AWS with ZDR, behind a server-side routing table
**Decision.** The app never calls model vendors directly. The proxy (owned by the backend researcher) holds the keys and routes each feature to the model named in a server-side table. Primary route: **Claude in Amazon Bedrock** with `data_retention_mode: none`. If Haiku 5.5 is not offered in the needed region, use Anthropic's own API (or Claude Platform on AWS) with its no-retention default.

**Reasoning.**
- **Fits the owner's AWS leaning.** The owner already favours AWS (S3, Nova). Bedrock gives a single bill, IAM, and a per-region retention mode of `none` [V, Bedrock data-retention docs].
- **Bedrock keeps data private.** Bedrock does not share data with model providers [V].
- **Nova stays reachable** later without a new vendor.
- **Anthropic's own API is a safe fallback.** By default it does not retain conversation content and does not train on it. Haiku 5.5 and Sonnet 5.5 are not among the "Covered Models" that require 30-day retention [V].
- **A server-side table means no app update** when models change, and that matters: model names churn yearly (OpenAI shuts down whisper-1 and the gpt-4o transcribe models on 2027-02-26 [V]).

**Rejected.**
- **OpenRouter.** It charges a 5.5% fee and adds another processor of the author's text. Its ZDR flag is good [V], but this design does not need its breadth.
- **Vercel AI Gateway.** No markup and ZDR are available [V]. Worth reconsidering only if the backend lands on Vercel.
- **Cloudflare AI Gateway.** No ZDR statement was found.
- **Direct calls from the app.** They put keys on the device and make quotas impossible to enforce.

**What would change my mind.**
- The backend is chosen outside AWS.
- The bake-off picks a non-Anthropic model. In that case keep the same proxy and switch only the route.

### D3. Pricing posture: an included allowance with a hard cap, no bring-your-own-key in v1, free for the first user
**Decision.** AI is part of the paid plan (or free during the beta). The proxy enforces a monthly per-user budget of about **$1.50 in model cost**, shown to the author as a simple meter ("plenty left", "running low"). It never shows tokens. Above the cap, AI features pause until the next month.

**Reasoning.**
- **The expected cost is small.** About $0.30–0.60 a month for a typical author (see the cost model in Appendix A). One allowance avoids metering anxiety.
- **Bring-your-own-key breaks the privacy promise.** A user's own key bypasses the proxy, so ZDR and quotas cannot be guaranteed. It also adds a settings screen to a lightweight app. Novelcrafter shows that bring-your-own-key appeals to power users [V2], which is a later concern.

**Rejected.**
- Per-request credits (they create anxiety).
- A separate "AI tier" at launch (premature with one user).
- Bring-your-own-key in v1.

**What would change my mind.**
- Real usage data shows the heaviest 10% of authors cost more than about $3 a month.
- Many users ask to use their own keys or local models.

### D4. Opt-in means the AI does not exist until switched on
**Decision.** The concrete rules:
1. **One master switch, off by default.** It is the single row "Writing assistant (AI)…" in Settings, the only AI string a non-opted-in user can ever see. It opens a consent sheet.
2. **With the switch off:**
   - No AI menus, buttons, panels, shortcuts, onboarding tips, or empty states that mention AI.
   - No AI code paths are initialised and no network calls go to the AI proxy endpoints.
   - Apple Writing Tools is disabled in Carrel's editors (`writingToolsBehavior = .none`) [V, Apple docs].
3. **Per-feature switches**, shown only after the master switch is on: Ideas and questions, Coworking notes, Critique, Organize captures. Each is off until the author turns it on, with a one-tap "turn on the recommended set".
4. **Per-project setting** with two values:
   - "AI may assist in this project" is the default once the master switch is on.
   - "Human-only project" is a hard lock: it hides AI in that project and adds the human-only flag to the project's authorship record.
5. **Per-item exclusion.** Any chapter, scene or world entry can be marked "Keep this out of AI". It is never sent to the model.
6. **Turning AI off** hides everything again. Existing AI notes are kept but hidden, not deleted, and the author can choose to delete them.

**Reasoning.**
- **The first user and the wider fiction audience are split.** About 42% of fiction authors use AI at least sometimes, and non-users are "nearly unanimously opposed" [V2, Publishers Weekly Nov 2025]. Of BookBub's non-users, 84% cite ethics [V2].
- **Scrivener markets having no AI** [V]. Showing nothing until opt-in is a selling point.
- **The Settings row is the one unavoidable exception.** Without it the feature could never be found.

**Rejected.**
- **AI visible but greyed out.** That breaks the owner's hard constraint.
- **A hidden gesture or developer menu to enable AI.** It cannot be found and feels sneaky.

**What would change my mind.** The owner wants the Settings row itself to be hidden behind something, such as an "Advanced" section.

### D5. Data flow: only the context needed, only at the moment of use, logged on the device
**Decision.**
- Text leaves the device only when an AI feature the author enabled makes a request: an explicit action, or a coworking trigger.
- The request carries only the context assembled for it (see D7), never the whole library.
- The proxy logs metadata only: user, feature, model, token counts and cost. It never logs prompt or response text.
- The app keeps an on-device **AI activity log** listing each request's time, feature, and what was included ("Chapter 3 (last 2,000 words), entries: Mara, The Salt Gate"). The author can view and clear it.

**Reasoning.** The log turns a privacy promise into something the author can check. Granola's "trace this line to its source" control [V] shows that authors value provenance links.

**Rejected.**
- Server-side storage of prompts for "quality improvement".
- Embeddings of the manuscript stored on the server (not needed; see D7).

**What would change my mind.** A future feature that genuinely needs server-side indexing, such as cross-device semantic search. It would need its own consent.

### D6. Content policy for dark and explicit fiction: handle refusals gracefully, add an exclusion flag, and offer a mature route only if the first user needs it
**Decision.**
- **v1:** the proxy turns model refusals into a neutral message ("The assistant skipped this passage"). Authors can mark scenes "Keep this out of AI".
- **Later, only if the owner confirms it is needed:** a "mature content" route on a provider with adjustable filters.

**Reasoning.**
- **Anthropic's usage policy prohibits depicting sexual acts and erotic chat, with no fiction exemption** [V, Anthropic AUP].
- Dark themes such as violence and grief are not named as prohibited, but where a refusal kicks in is unspecified [V].
- **Critiquing the author's own explicit scene may be refused** [A].
- **Gemini is the only provider checked that exposes adjustable sexual-content filters through its API** (`off` / `block_only_high`) [V]. That makes it the natural mature route.
- **Nova Lite and Pro moderation can be customised** [V2].
- **The core features avoid most of the conflict.** They generate questions and comments, not explicit prose.

**Rejected.**
- Building a second provider in v1 "just in case". It violates the preference for fewer providers.
- Trying to bypass filters with prompts. Unreliable and against the vendors' terms.

**What would change my mind.** The first user writes explicit romance or fan fiction. That is an open question for the owner (Q1).

### D7. Context assembly: a cached world digest plus name-matched entries plus chapter summaries, with no vector database in v1
**Decision.** Each request is built as a prefix that can be cached, followed by a small fresh tail:
1. **Stable, cached:** system prompt, project card (title, genre, point of view and tense, premise), and a **world digest**: one line per world entry (name, aliases, tags, first line).
2. **Retrieved:** full text of world entries named in the current working window. Names are found with the same name/alias matcher that drives in-editor highlighting (non-AI, deterministic).
3. **Long-range memory:** **chapter summaries** of about 150 words each. They are generated lazily the first time AI is used and refreshed when a chapter changes substantially. They are stored on the device as AI-authored hidden metadata, and the author can view them.
4. **Working window:** the current document near the cursor, about 1–3K tokens. For critique, the whole chapter.

**Reasoning.**
- **Novel-sized world bibles are small** [A]: typically 5–30K tokens. A digest plus exact name matching retrieves the right entries with no embeddings.
- **The same matcher already exists** for highlighting.
- **Caching the stable prefix cuts input cost by about 90%** on repeated calls [V, cache read is 0.1x].
- **Requests stay under 100K tokens** to keep Haiku's cheaper price tier [V].

**Rejected.**
- Embeddings and a vector store in v1 (more infrastructure; the manuscript would have to be indexed on a server or with an on-device model).
- Sending the full manuscript on every call (it exceeds 100K on long novels, and it is wasteful).

**What would change my mind.** The bake-off shows ideation misses relevant material that name matching cannot find, for example themes or unnamed events. If so, add on-device embeddings later.

### D8. Ideation offers options and questions, never prose
**Decision.**
- The ideation panel (and a selection action, "Ask about this…") returns **structured cards**: questions to consider, options (3–5 short possibilities, each one sentence), connections to existing world entries, and contradictions.
- Cards can be pinned to the chapter's notes (kept as AI-authored), dismissed, or used to start a world entry. The entry's content stays empty for the author to write.
- **No "write this scene" button.**

**Reasoning.**
- **The Authors Guild's Human Authored programme** allows high-level brainstorming and outlining. It treats using AI to develop characters and plot as against its spirit, and does not allow AI-written sentences in the body beyond a de minimis amount [V, Authors Guild FAQ].
- **KDP** counts brainstorming as "AI-assisted", which needs no disclosure, but AI-written text as "AI-generated" even after heavy edits [V, KDP help page].
- **Questions and options keep the author doing the writing,** so the work stays disclosable as AI-assisted at most.

**Rejected.**
- Sudowrite-style "Write", "Describe" or "continue" prose generation. It is the feature that drives backlash [V2] and undermines originality claims.
- Cursor-style ghost text in the manuscript (same reason).

**What would change my mind.** The owner explicitly wants prose drafting. If so, it would be a separate, loudly labelled later intent, and its output would always be AI-attributed.

### D9. Coworking: an assistant that jots AI note blocks into notes documents, not manuscript chapters
**Decision.** Details in §2. The essentials:
- **Where.** Coworking runs in **notes and idea documents** (chapter notes, the inbox, world entries), never inside chapter prose by default.
- **What it adds.** AI note blocks with a distinct style and node type.
- **When.** It triggers on a pause (with a minimum of new material), explicitly with ⌘J, or by clicking the margin. It may decline to say anything.
- **Limits.** At most one contribution every 2 minutes, at most 3 notes per trigger, and a per-session cap.

**Reasoning.**
- This is the owner's favourite feature, and it can be built without touching prose.
- **Granola** shows the pattern works: human notes in black, AI additions in grey, editing a grey line turns it black, and each line links to its source [V].
- **iA Writer** shows that authors want AI text marked by its look [V].

**Rejected.**
- Inline coworking inside the manuscript.
- A chat sidebar as the main surface (a chat does not build a document).
- Always-on per-keystroke suggestions (noisy and costly).

**What would change my mind.** The first user, after a trial, wants margin notes beside chapter prose. That can be added as margin-only, still never in the text.

### D10. Provenance: every character records its origin, and AI origin is never washed out by editing
**Decision.**
- **The editor's text model carries an authorship attribute on every text run:**
  - `human.typed`
  - `human.dictated`
  - `human.pasted.external`
  - `imported.unknown`
  - `ai.generated` (with feature, model and request id)
  - `system.writingTools` (only if the author enables Apple Writing Tools)
- **Edits keep their origin.** Characters the human types are human. Untouched AI characters stay AI.
- **"Make it mine" is just editing.** No action can relabel AI text as human. The only way to make AI text human is to retype it.
- **Copy and paste inside Carrel keeps the attribution.**

**Reasoning.**
- **Grammarly's Authorship has a laundering hole.** In a Plagiarism Today test, AI text run through Grammarly's "humanize" feature reported as "75% typed by a human" [V2, Plagiarism Today].
- **Granola's "edit turns it black"** is pleasant, but too loose for a provenance record.
- **iA Writer stores authorship ranges in a file appendix with an integrity hash** [V]. That validates the storage approach.
- **It costs almost nothing.** The attribute is needed for paste and import anyway. It must be in the editor's document model from day one, because adding it later means migrating every document.

**Rejected.**
- Detecting AI text after the fact (unreliable [V2]).
- Recording keystroke timing as proof. It fails against retyped AI text [V, Witnessd paper], is invasive, and produces heavy data.

**What would change my mind.** None expected. This is cheap insurance.

### D11. Spelling: the system spellchecker plus the world dictionary (not AI, always on); grammar from Harper later; AI proofreading only as comments
**Decision.**
- **v1 spelling:** Apple's `NSSpellChecker` / `UITextChecker`. Names, places and aliases from world entries are injected as per-document ignored words (`setIgnoredWords` per document tag on macOS, `ignoreWord` on iOS) [V, Apple docs]. That covers invented names without polluting the user's system dictionary. Dialogue and dialect words get "Add to this project's dictionary".
- **Later grammar:** **Harper**, which is Apache-2.0, Rust, offline and English-only [V]. It is embedded through a Rust static library, an approach that is feasible but not yet proven [A]. It has per-rule toggles, with fiction defaults that relax fragment and passive-voice rules in dialogue.
- **AI proofreading:** part of Critique (D12), as comments only.

**Reasoning.**
- **Nothing leaves the device.**
- **Word-level spell and grammar checking is explicitly allowed** under the Authors Guild certification [V].
- **None of it is AI**, so it works with AI off.

**Rejected.**
- **LanguageTool.** The self-hosted server is Java and lacks the AI rules (those are cloud-only) [V]. Its n-gram data is about 8 GB [V]. The public API forbids automated requests and limits each IP to 20 requests a minute [V]. The paid API sends text to a third party.
- **Grammarly.** No public grammar API [V].
- **An LLM-based always-on grammar checker.** It costs money, leaves the device, and would be AI by default.

**What would change my mind.** The first user writes mainly in a language other than English, because Harper is English-only.

### D12. Critique gives editor-style comments anchored to ranges and never rewrites prose
**Decision.**
- **Two modes:**
  - "Chapter read", on demand (Haiku 5.5).
  - "Deep read" of the whole manuscript, opt-in and occasional (Sonnet 5.5, run as a batch at half price).
- **Output is a list of comments,** each anchored to a text range and given a category:
  - Pacing
  - Clarity
  - Continuity, checked against the world bible and earlier chapter summaries
  - Show vs tell
  - Character voice
  - Proofreading
- **Each comment** has a severity, the reasoning, and optionally a question for the author.
- **No replacement text by default.** For mechanical proofreading such as typos, a "suggested fix" may show, and accepting it inserts AI-attributed characters. The author can switch proofreading suggestions off.
- **The author chooses the focus** before running ("only continuity", "beta reader: how did this feel?").

**Reasoning.**
- **Commenting matches how human editors and beta readers work,** keeps the prose human, and stays within the Authors Guild's limits on AI help [V].
- **Continuity checking is where the world bible pays off**, and generic tools cannot do it.

**Rejected.**
- Rewrite and "improve" buttons.
- An automatic critique on every save (costly and nagging).

**What would change my mind.** The bake-off shows Haiku's continuity comments are mostly wrong. If so, move the chapter read to Sonnet 5.5 (about 20x the cost, still well under $1 a month at typical use).

### D13. Human-authored record: an exportable authorship report, not a certificate
**Decision.** Export a "Human-authored record" (PDF plus JSON) per project. It contains:
- Share of characters by origin, per chapter.
- Whether the project was locked Human-only.
- AI features used and how often (from the activity log, without content).
- Whether any AI-origin characters are in the manuscript, and where.
- A plain mapping to **KDP**:
  - no AI in the text, or ideas only = "AI-assisted, no disclosure needed"
  - AI characters in the text = "AI-generated, disclose" [V]
- A mapping to the **Authors Guild Human Authored** criteria [V].
- A content hash of the manuscript at export time.

It is clearly **not** a certification. It points to the Authors Guild programme (free for members, $10 per title otherwise [V]).

**Reasoning.**
- **Platforms mostly rely on the author declaring AI use.** KDP's disclosure is internal and not shown to readers [V]. Royal Road has tiered AI tags [V]. The US Copyright Office requires AI-generated material to be disclaimed in registrations [V].
- **A per-span record makes those declarations accurate and easy.**

**Rejected.**
- **A signed "proof of human authorship" certificate.** It overclaims, because process evidence cannot prove who had the ideas [V, IETF Proof of Process draft].
- **C2PA-for-text.** Immature: the annex numbering is disputed and Unicode has raised concerns [V2].

**What would change my mind.** A retailer or the Authors Guild publishes a machine-readable provenance format. If so, export to it.

### D14. AI art: cut from v1. If ever built, private reference images only, through Apple's Image Playground sheet
**Decision.**
- **No AI image generation in v1 or core.**
- A **stretch** intent may present Apple's **Image Playground sheet** (iOS/macOS 27, running on Private Cloud Compute (PCC), Apple's server-side AI compute) for private character and mood references, shown only when AI is on.
- **Images are labelled AI,** kept out of exports by default, and never offered as covers.
- **Maps:** support importing images and links from non-AI tools, and recommend **Azgaar's Fantasy Map Generator** (MIT licence; maps may be sold commercially) [V].

**Reasoning.**
- **Backlash is strongest for public-facing art:**
  - Tor's *Gothikana* cover in 2024 [V].
  - Two New Zealand books disqualified from the 2026 Ockham awards over AI covers [V2].
- **The Authors Guild calls AI cover art "against the spirit"** of Human Authored [V].
- **Prompt-only images are not copyrightable** [V, US Copyright Office Part 2 report], so an AI cover cannot be protected.
- **Fan-fiction communities are hostile** [V2]: 86% of surveyed fan writers and readers want AI disclosure.
- **Apple's on-device `ImageCreator` API stops working in OS 27** [V]. The replacement is a system sheet with no per-image cost documented [V2], so it is the cheapest option to build if ever wanted.
- **Third-party generation is cheap** but means another provider:
  - Nano Banana 2 Lite at $0.0336 an image [V].
  - FLUX.2 [pro] at $0.03 per megapixel [V].
- **I believe it should be cut.** It is the AI feature most likely to cost Carrel goodwill with the exact audience it wants, and it does not help anyone write.

**Rejected.**
- Cover mock-ups (all the risks above).
- Bedrock Nova Canvas (reportedly deprecated on 2026-09-30, unverified [V2]).
- A third-party image provider (one more vendor for a feature that should be cut).

**What would change my mind.** The first user, after hearing the trade-offs, really wants private character portraits. Then build the Image Playground stretch intent, which needs no new provider.

### D15. Voice capture: on-device transcription labelled "Dictation" (not AI); AI only for filing captures
**Decision.**
- **Recording and transcription:** recordings are transcribed on the device with Apple **SpeechAnalyzer/SpeechTranscriber** (iOS/macOS 26+, fully on the device, free) [V]. **DictationTranscriber** is the fallback on older devices; it supports `contextualStrings`, which are fed from world names so invented names transcribe correctly [V].
- **Labels:** the features are called "Voice note" and "Dictation". They are available with AI off, because they are not AI to the user and nothing leaves the device.
- **Apple Watch:** it records audio only, because Apple says SpeechTranscriber works on every platform except watchOS [V]. The iPhone transcribes when the recording syncs.
- **Where captures go:** to the Inbox.
- **Filing with AI off:** non-AI suggestions by world-name matching ("mentions Mara, Chapter 7?").
- **Filing with AI on** ("Organize captures"): Haiku 5.5 suggests a destination (chapter, character, note) with a one-line reason. The author taps to accept, and nothing is filed automatically by default.
- **Authorship:** dictated text is marked `human.dictated`.
- **No hosted transcription in v1.**

**Reasoning.**
- **It costs nothing and keeps the author's voice on the device.**
- **Apple's accuracy is competitive with Whisper Small in third-party English tests** [V2].
- **A hosted fallback can wait.** If one is ever needed, Amazon Transcribe at $0.006/min stays within AWS [V], and OpenAI gpt-transcribe at about $0.0045/min is the quality option [V].

**Rejected.**
- **Deepgram, AssemblyAI, ElevenLabs or Groq Whisper:** another provider, with unverified retention terms.
- **Nova Sonic:** a speech-to-speech conversation model, not a transcription product [V].

**What would change my mind.** Accuracy on the first user's real voice notes (accent, noise, invented names) is poor. Then add Amazon Transcribe behind the proxy.

### D16. Apple on-device models (the Foundation Models framework): not in v1; later, an "on-device only" tier for small tasks
**Decision.** v1 uses the cloud route only. A later intent adds Apple's Foundation Models framework as an optional "on-device only" mode for:
- capture filing,
- tagging,
- short note titles,
- chapter-summary drafts,
- the Apple Watch, via Private Cloud Compute.

**Reasoning.**
- **What it offers:** free and private, but about a 3B-parameter model [V].
- **Small context:** 4K tokens guaranteed, possibly 8K on newer OS versions [V].
- **Guardrails** block violence and adult material by default. The permissive mode is only for transforming text and may still refuse [V].
- **Not available everywhere:** it needs Apple Intelligence hardware and the user's opt-in [V].
- **The model changes with OS updates, and there is no way to pin a version** [V].
- **Too weak for continuity critique or grounded ideation,** and inconsistent across devices.
- **Private Cloud Compute is worth watching.** It is new in OS 27 for third-party apps: a 32K context, no stored prompts, free below 2M downloads, and a daily per-user quota. It needs a managed entitlement [V2, from the WWDC26 session]. It could later become a zero-cost route, but its guardrails cannot be configured.

**Rejected.** Making on-device the default AI (quality and availability).

**What would change my mind.** The bake-off shows the Private Cloud Compute model is good enough for ideation and coworking. It would then be free to Carrel and private, so it would be worth adopting.

### D17. Apple Writing Tools: disabled in Carrel's editors by default, even with AI on
**Decision.**
- Set `writingToolsBehavior = .none` on Carrel's text views [V, Apple docs].
- An advanced toggle, "Allow Apple Writing Tools in the editor", appears only when AI is on. When enabled, text changed during a Writing Tools session is attributed `system.writingTools`. This relies on the text view's Writing Tools delegate callbacks [A, to verify].

**Reasoning.** Writing Tools rewrites prose. Left on, it would put AI text into the manuscript without provenance and show AI UI to users who never opted in.

**Rejected.** Leaving the system default on.

**What would change my mind.** Apple removes the opt-out API.

### D18. Collaborators: the project setting is a ceiling, each person's own switch is the floor
**Decision.**
- **Two conditions for AI in a shared project.** A collaborator can use AI there only if the project allows it **and** their own master switch is on.
- **Human-only projects** block AI for everyone.
- **Attribution:** AI notes created by a collaborator are attributed "AI, requested by Sam".
- **Collaborators with AI off** never see AI note layers; those stay hidden for them.
- **AI characters already in the manuscript** remain visible as text, because it is the content, with authorship shown in the authorship view.
- **Owner's choice:** the project owner can choose "Collaborators' AI notes are visible to me" (off by default).
- **The authorship record counts every collaborator's AI use.**

**Reasoning.**
- An author's human-only claim must not be undermined by an editor's tools.
- People who opted out should not be exposed to AI UI.

**What would change my mind.** The owner wants editors' AI critiques to be shareable as normal comments. That is possible, but the comments must stay AI-attributed.

---

## 2. Feature designs

### 2.1 AI coworking: the concrete design

**Where it lives.**
- Chapter notes, the Inbox, idea documents and world entries: anywhere the author jots.
- It does not run inside chapter prose, which is protected by default.

**How it looks (structural and visual distinction).**
- **Structure.** AI contributions are their own **block node type** (`assistantNote`), never mixed into a human paragraph's run. Each carries:
  - a type: question, connection, possibility or continuity flag
  - a source list: which entries or chapters it drew on
  - the request id and model
  - a timestamp
- **Look:**
  - A different typeface treatment: the same family in italic or a lighter weight, set in a smaller size.
  - A tinted left rule and a small "assistant" glyph. The glyph is not a sparkle emoji: use a quiet mark such as "¶ā" or a pencil-in-circle.
  - Slightly indented.
  - Hovering or tapping shows the sources (borrowed from Granola) [V].
- **Authorship view.** A global toggle colours every character by origin, borrowed from iA Writer's Authorship [V]. Human text stays the default colour; AI text gets a gradient tint.

**Actions on an AI note.**
- **Keep.** It becomes a normal part of the note but stays AI-attributed.
- **Dismiss.** It is removed, and the author can optionally say why: "not useful", "wrong", "too much". That feedback tunes frequency.
- **Reply.** The author asks a follow-up and the thread continues, nested.
- **Make it a world entry, or add it to a chapter's notes.** It moves with attribution.
- **Promote into the manuscript** is deliberately unavailable for prose. Notes can be moved into chapter *notes* only.
- **Editing.** An AI note's text can be edited. Typed characters become human, the rest stays AI (D10).

**Triggers.**
1. **Pause.** About 20 s idle (configurable: off / gentle / chatty) **and** at least 40 new words or a newly finished bullet or paragraph since the last contribution.
2. **Explicit.** ⌘J or the "Think with me" button: the assistant contributes immediately on the current block or selection.
3. **Margin.** Clicking the margin next to a block asks about that block only.

**Keeping it quiet.**
- The model must return structured output `{speak: bool, notes: [≤3]}` and is told to stay silent unless it has something specific and new.
- The previous notes in the document are passed in, and duplicates are dropped.
- **Limits:**
  - at most 1 automatic contribution per 2 minutes,
  - at most 30 automatic contributions per document per day,
  - after 3 dismissals in a row, automatic triggers pause for the session.
- No automatic triggers while the author is typing fast, at more than 1 word per second over the last 10 s.
- Notes animate in quietly, with no sound and no badge.

**Cost control.**
- The stable prefix (system prompt, project card, world digest) is cached. Each call adds only the working window of about 1–2K tokens and returns at most about 300 tokens.
- Haiku 5.5 with thinking disabled.
- Estimated cost: about $0.0005 per call [A, from list prices], so 300 calls a month cost about $0.15.

**Prior art: what to borrow and what to avoid.**

| Product | Borrow | Avoid |
|---|---|---|
| **Granola** [V] | Grey AI text beside human text; trace each line to its source. | "Edit it and it becomes yours", which is too loose for provenance. |
| **iA Writer Authorship** [V] | Per-author colouring; authorship stored with an integrity hash; a per-author character count. | Manual-only attribution. Carrel attributes AI text automatically when it is inserted. |
| **Grammarly Authorship** [V] | Categories by origin (typed, pasted with source, AI). | The humanise laundering hole. |
| **Novelcrafter** [V] | An explicit "what the AI sees" context picker. Carrel shows it as the sources list and the activity log. | |
| **Sudowrite** [V] | The Story Bible as grounding. | Prose generation. |
| **Lex, Notion AI** [V2] | Calling the assistant from inside the document. | Chat as the main surface. |
| **Cursor-style ghost text, Google Docs "Help me write"** [A, not researched] | Nothing, for prose. Ghost text is exactly the "writes for you" pattern to avoid. | |

### 2.2 Ideation panel
- **Entry points:**
  - "Ask about this…" on a selection or world entry
  - an "Ideas" tab in the right sidebar (visible only with AI on)
  - templates: "What could go wrong here?", "What does [character] want in this scene?", "Questions a reader would ask", "Unused threads from earlier chapters"
- **Output:** cards (D8). Each shows its sources. Cards can be regenerated with a different angle.
- **Default length:** 3–5 cards of one or two sentences each.

### 2.3 Critique
Comments appear in the existing comment and review UI, as an author named "Assistant" (D12). The flow:
1. Choose the chapter and the focus.
2. The app shows an estimate of the cost against the allowance ("uses about 2% of this month's allowance").
3. Results stream in.
4. Comments can be dismissed, resolved, or answered.
5. Continuity comments link to the world entry or chapter they conflict with.

### 2.4 What the proxy must provide (for the backend researcher)
1. **Authentication** with the app's user token. Requests are scoped per user and per project.
2. **Endpoints:** `POST /ai/{feature}`, where feature is one of `ideate`, `cowork`, `critique`, `deepread`, `route-capture`, `summarize`. Each streams results (SSE) and accepts a JSON body: `{context_blocks[], cache_hints, instruction, schema_id}`. **System prompts and output schemas live on the server, with versions.**
3. **Server-side routing table:** feature → provider, model, effort and max tokens. Hot-reloadable, with a per-feature kill switch.
4. **Quotas:**
   - a per-user monthly cost budget, plus per-feature rate limits (for example coworking at most 1 call per 20 s)
   - responses carry `quota_state` (ok / low / exhausted)
   - a pre-flight estimate endpoint for critique
5. **Privacy:**
   - no logging of prompt or response bodies
   - only metadata is stored: user, feature, model, input, cached and output tokens, cost, latency, refusal flag
   - provider accounts set to ZDR or no-retention
   - no training opt-ins
6. **Error normalisation:** provider refusals become `{refused: true, reason_category}`. Errors carry a retry flag.
7. **Prompt-caching support:** stable ordering of system prompt, then project card, then digest, with cache breakpoints placed by the proxy.
8. **Batch path** for the deep read, at half price [V].
9. **An admin view** of cost per user per month.

---

## 3. Proposed intents

Tiers:
- **foundation:** must exist before AI features are built, or is cheap now and expensive later.
- **core v1:** in the first release that ships AI.
- **later:** after v1.
- **stretch:** optional.

Intents AI-10, AI-13 and AI-02 also concern the editor and capture researchers. Merge them with theirs if they overlap.

### AI-01: AI master switch and hidden-by-default feature gating — *foundation*
**Goal.** Make AI provably invisible and inert until the author opts in. A single settings row opens the consent flow. Per-feature, per-project and per-item switches control everything after that.

**In scope.**
- The master switch.
- Per-feature switches.
- Per-project "Human-only" lock.
- Per-item "Keep this out of AI" flag.
- One gate in code that every AI UI and network path must check.
- Hiding the AI UI and keeping existing AI notes when AI is turned off.

**Out of scope.**
- Consent copy (AI-04).
- Individual features.
- Collaborator rules (AI-16).

**Acceptance criteria.**
- With a fresh install, a UI test walks every screen and menu and finds no AI string except the single settings row.
- With AI off, a network test shows zero requests to `/ai/*` during a scripted editing session.
- Turning AI off hides all AI notes and controls. Turning it back on restores them unchanged.
- In a Human-only project, no AI control appears even when the master switch is on.
- An item flagged "Keep this out of AI" never appears in any assembled request (unit test on the context assembler).

**Depends on.** The editor shell and settings (other researchers).

### AI-02: Per-character authorship in the document model — *foundation*
**Goal.** Every text run records its origin (human typed, dictated or pasted; imported; AI with its request id; Writing Tools), so Carrel can mark AI text and produce an honest authorship record. Must land with the first editor document format.

**In scope.**
- The authorship attribute in the document model and its sync and merge behaviour.
- Attribution rules for typing, paste (inside Carrel vs from elsewhere), import and dictation.
- The rule that editing never relabels untouched characters.
- An authorship view toggle that colours text by origin.

**Out of scope.**
- The report export (AI-12).
- AI features themselves.

**Acceptance criteria.**
- Typing inside an AI-origin span marks only the typed characters as human. A test covers insert, delete and replace.
- Copy and paste within Carrel keeps the attribution. Paste from another app is `human.pasted.external`.
- Imported documents are `imported.unknown`.
- Authorship survives save, reload, sync and a two-device merge.
- No API exists that sets an AI span to a human origin (code review plus a test).

**Depends on.** The editor document model and sync (other researchers).

### AI-03: AI proxy client contract and routing table — *foundation*
**Goal.** Define and implement the app side of the proxy contract in §2.4, with the backend researcher's proxy providing the other side. Model choices live in a server-side table, so swapping models needs no app release.

**In scope.**
- The request and response schema.
- Streaming client.
- Error and refusal handling.
- `quota_state` handling.
- Server-side prompt and schema versions.
- The routing table, initially Haiku 5.5 for all features and Sonnet 5.5 for the deep read.
- A ZDR / no-retention provider configuration.
- Metadata-only logging.

**Out of scope.**
- Proxy hosting and auth infrastructure (backend intent).
- The per-feature prompts themselves.

**Acceptance criteria.**
- Changing a feature's model in the routing table takes effect without an app update (demonstrated by switching to a second model).
- A forced provider refusal surfaces as "The assistant skipped this passage", not an error dialog.
- Proxy logs contain no prompt or response text (inspected in a test run).
- The provider account shows retention set to none or zero, documented with a screenshot or config.
- Prompt-cache hits are visible in the usage metadata on repeated coworking calls (cached tokens > 0).

**Depends on.** The backend proxy and auth (other researcher).

### AI-04: Consent sheet, plain-language AI policy and on-device activity log — *foundation*
**Goal.** Make the opt-in informed and checkable. The author sees what is sent, to whom, and that it is never used for training, and can review every request afterwards.

**In scope.**
- The consent sheet shown when turning on the master switch.
- The AI policy page (see Appendix B).
- The on-device activity log (time, feature, items included, approximate cost) with view and clear actions.
- A link from every AI surface to "What did the assistant see?"

**Out of scope.**
- Legal review (open question Q6).
- Server-side data deletion (handled by the backend).

**Acceptance criteria.**
- The master switch cannot be turned on without the consent sheet being shown and confirmed.
- Every proxy request creates one log entry listing the included chapters and entries by name.
- The policy names the provider(s), the retention settings and the no-training terms, and is reachable from Settings.
- Clearing the log removes all entries.

**Depends on.** AI-01, AI-03.

### AI-05: Model bake-off and prompt evaluation set — *foundation*
**Goal.** Before locking the routing table, compare candidate models on the first user's real material, scored by the owner and first user. Quality of these small models for fiction is unverified.

**In scope.**
- About 30 test cases: 10 ideation, 10 coworking, 5 chapter critiques, 5 capture-routing.
- Taken from a consenting real project, or a sample project.
- Candidates:
  - Haiku 5.5 (thinking off and low effort)
  - gpt-6-luna
  - Nova 2 Lite
  - Gemini 3.1 Flash-Lite
  - Sonnet 5.5 for critique
  - optionally Apple's Private Cloud Compute model
- Blind side-by-side ratings.
- Latency and cost recorded per case.
- Refusal rate on dark material.
- The remaining verification gaps (Sources § Gaps).

**Out of scope.**
- Building the features.
- Automated LLM judges beyond a sanity pass.

**Acceptance criteria.**
- A results table with rating, median time to first token, cost per call and refusal count, per model per feature.
- The routing table is updated, or confirmed, with a written rationale.
- Prices confirmed against the vendor pricing pages on the day of the run.
- Haiku 5.5 availability on Bedrock in the target region confirmed or ruled out.

**Depends on.** AI-03 (or a script that hits the providers directly).

### AI-06: Context assembler (project card, world digest, name-matched entries, chapter summaries) — *core v1*
**Goal.** Build the shared component that turns the author's project into a small, cacheable request, so every AI feature is grounded in their world (D7).

**In scope.**
- The project card.
- The world digest.
- Entry retrieval through the existing name/alias matcher.
- Lazy chapter summaries: AI-authored, stored on the device, viewable by the author, refreshed when a chapter changes substantially.
- Stable prefix ordering for caching.
- A token budget, keeping each request under 100K tokens.
- Honouring the "Keep this out of AI" and Human-only flags.

**Out of scope.**
- Embeddings and vector search (later, if AI-05 shows a need).
- A server-side index.

**Acceptance criteria.**
- For a test project, a request about a paragraph that names "Mara" includes Mara's full entry and the digest, and nothing excluded.
- The assembled prefix is byte-identical across two calls with no project changes, so it caches.
- Requests never exceed the configured token budget. Overflow trims the oldest summaries first.
- The author can open "What did the assistant see?" and read the exact assembled context.

**Depends on.** AI-01, AI-03, world entries and the name matcher (editor researcher).

### AI-07: Ideation, with questions and options grounded in the world — *core v1*
**Goal.** Give the author structured question, option, connection and contradiction cards about a selection, entry or chapter, never prose (D8).

**In scope.**
- The "Ask about this…" action.
- The Ideas sidebar.
- 4–6 templates.
- Cards with sources.
- Pin, dismiss and regenerate.
- Start a world entry from a card, with the body left empty.

**Out of scope.**
- Prose generation.
- Chat history beyond a single thread per card.

**Acceptance criteria.**
- Output is schema-validated cards. No card exceeds 2 sentences. There is no "write this" action anywhere.
- Each card shows the entries and chapters it drew on.
- A pinned card is stored as AI-origin text (checked through AI-02).
- Median time to first card under 2.5 s on Wi-Fi, measured over 20 requests [target, A].

**Depends on.** AI-06.

### AI-08: Coworking, with the assistant jotting notes in notes documents — *core v1*
**Goal.** Make notes documents build up over time as the assistant adds clearly distinct, sourced AI note blocks on pauses or on request (§2.1).

**In scope.**
- The `assistantNote` block type and its styling.
- Pause, ⌘J and margin triggers.
- The structured response with `speak` and up to 3 notes.
- The rate limits and the pause after 3 dismissals.
- Keep, dismiss, reply, and move to world entry or chapter notes.
- The chatty / gentle / off setting.

**Out of scope.**
- Coworking inside chapter prose.
- Voice input inside coworking.
- Multi-user coworking.

**Acceptance criteria.**
- In a scripted 30-minute jotting session, no more than 15 automatic contributions are made and none within 2 minutes of the previous one.
- A response with `speak: false` inserts nothing.
- After 3 consecutive dismissals, automatic triggers stop for the session (explicit ⌘J still works).
- Editing an AI note marks only the typed characters as human.
- Measured cost of the scripted session is under $0.02.

**Depends on.** AI-02, AI-06.

### AI-09: Critique, with editor and beta-reader comments — *core v1*
**Goal.** On request, review a chapter for pacing, clarity, continuity against the world bible, show vs tell, voice and proofreading, producing anchored comments and never rewritten prose (D12).

**In scope.**
- Focus picker.
- A pre-flight estimate of the allowance used.
- Streaming comments into the review UI as "Assistant".
- Continuity links.
- Proofreading suggestions with an option to accept that inserts AI-origin characters, and a setting to turn them off.
- Dismiss and resolve.

**Out of scope.**
- The full-manuscript deep read (AI-11).
- Rewrite and "improve" actions.
- Automatic critique on save.

**Acceptance criteria.**
- Every comment is anchored to a valid range and has a category and severity.
- With proofreading suggestions off, no comment contains replacement text (schema-enforced).
- A seeded continuity error (eye colour contradicting the world entry) is flagged on a test chapter.
- A typical 5,000-word chapter critique costs under $0.02 and starts streaming within 4 s [target, A].

**Depends on.** AI-06, the comments and review UI (editing researcher).

### AI-10: Spellcheck with the world dictionary — *core v1 (not AI)*
**Goal.** Stop invented names, places and dialect words being flagged as misspellings, using the system spellchecker fed from world entries, entirely on the device (D11).

**In scope.**
- Ignored words per document or project, filled from world names and aliases (`setIgnoredWords` / `ignoreWord`).
- "Add to project dictionary".
- Updates the list live when entries change.
- Writing Tools set to `.none` in Carrel's editors (D17).

**Out of scope.**
- Grammar (AI-15).
- AI proofreading (AI-09).

**Acceptance criteria.**
- A new character name stops being underlined within 1 s of the entry being saved.
- Project words never appear in the system-wide learned dictionary (`hasLearnedWord` is false).
- Works with AI off and offline.
- Writing Tools does not appear in the manuscript editor's context menu [to verify, A].

**Depends on.** World entries and the editor.

### AI-11: Deep read of the whole manuscript — *later*
**Goal.** An occasional, opt-in critique of the whole manuscript (arcs, continuity across chapters, pacing over the book) on Sonnet 5.5, run as a batch at lower cost.

**In scope.**
- An explicit start with a cost estimate.
- Batch submission through the proxy.
- A notification when done.
- A report in the form of grouped comments plus a short overview.

**Out of scope.**
- Rewrites.
- Running on a schedule.

**Acceptance criteria.**
- A 100K-word manuscript run completes and costs under $1 (measured).
- Results are anchored comments plus a summary, all AI-attributed.
- Cancelling before completion costs nothing beyond tokens already processed.

**Depends on.** AI-09, the AI-03 batch path.

### AI-12: Human-authored record export — *later*
**Goal.** Export a per-project authorship report that helps authors answer KDP, Authors Guild and Copyright Office questions honestly (D13).

**In scope.**
- PDF and JSON.
- Share of characters by origin, per chapter.
- Human-only lock status.
- Count of AI features used.
- Locations of AI-origin text in the manuscript.
- The KDP and Authors Guild mapping text.
- A content hash.
- A clear "not a certification" statement.

**Out of scope.**
- Cryptographic signing.
- C2PA.
- Keystroke replay.

**Acceptance criteria.**
- For a test project with one AI-origin sentence in chapter 4, the report shows it under chapter 4 and the KDP mapping says "AI-generated, disclose".
- For a Human-only project, the report says so and shows 0 AI characters.
- The JSON validates against a published schema.
- The hash changes if any manuscript character changes.

**Depends on.** AI-02, AI-04 (activity log).

### AI-13: Voice notes with on-device transcription — *core v1 (not AI)*
**Goal.** Capture spoken ideas on iPhone and Mac (and, by sync, the Watch) and transcribe them on the device into the Inbox, labelled "Voice note", with no AI switch needed (D15).

**In scope.**
- Recording.
- SpeechTranscriber, with DictationTranscriber as the fallback.
- World names as `contextualStrings`.
- Audio kept alongside the transcript.
- `human.dictated` authorship.
- Inbox delivery.
- Non-AI filing suggestions by name matching.

**Out of scope.**
- Hosted transcription.
- AI filing (AI-14).
- The Watch app UI (stretch, capture researcher).

**Acceptance criteria.**
- A 3-minute note transcribes fully offline in airplane mode.
- A character name that is in the world dictionary is transcribed correctly in 4 out of 5 test recordings [target, A].
- No UI string says "AI".
- The transcript carries the `human.dictated` origin.

**Depends on.** The inbox (capture researcher), AI-02.

### AI-14: Organize captures with AI suggestions — *later*
**Goal.** When AI is on, suggest where each inbox capture belongs (chapter, character, note), with a reason. The author accepts with one tap.

**In scope.**
- A batched classification call per capture on Haiku 5.5, given chapter titles, the world digest and the capture text.
- Up to 3 ranked destinations.
- Accept, choose another, or dismiss.
- An optional "auto-file when very confident" setting, off by default.

**Out of scope.**
- Rewriting or summarising the capture text.
- On-device classification (AI-18).

**Acceptance criteria.**
- On a 20-capture test set, the top-1 suggestion matches the author's choice for at least 70% [target, A].
- Nothing is filed without a tap unless auto-file is on.
- Cost for 60 captures is under $0.05.

**Depends on.** AI-13, AI-06.

### AI-15: Offline grammar with Harper — *later (not AI)*
**Goal.** Offer on-device English grammar checking tuned for fiction, without sending text anywhere.

**In scope.**
- Embedding Harper (Rust) through a static library or WASM.
- Per-rule toggles.
- Fiction defaults: relaxed rules inside dialogue.
- The world dictionary.

**Out of scope.**
- Languages other than English.
- LLM grammar checking.

**Acceptance criteria.**
- Checks a 5,000-word chapter in under 200 ms on an M1.
- Rules inside quoted dialogue can be suppressed.
- Works offline with AI off.
- The licence (Apache-2.0) is recorded in the app's acknowledgements.

**Depends on.** AI-10.

### AI-16: Collaborator AI rules — *later*
**Goal.** Make AI behave correctly in shared projects (D18), so a human-only claim cannot be undermined by a collaborator's tools.

**In scope.**
- The project ceiling combined with each user's own switch.
- Attribution of AI notes to the person who requested them.
- Hiding AI layers from collaborators with AI off.
- Owner visibility setting.
- Authorship record includes every collaborator's AI use.

**Out of scope.** Collaboration itself (other researcher).

**Acceptance criteria.**
- In a Human-only shared project, a collaborator with AI on sees no AI controls.
- A collaborator with AI off sees no AI note blocks.
- AI text inserted by a collaborator appears in the owner's authorship report attributed to them.

**Depends on.** Collaboration, AI-01, AI-02, AI-12.

### AI-17: Mature-content route — *later (conditional on Q1)*
**Goal.** If authors of explicit fiction need critique and ideation that the main model refuses, route Mature-flagged projects to a provider with adjustable filters, such as Gemini with safety settings lowered.

**In scope.**
- A project "Mature content" flag.
- The proxy routing rule.
- Testing the new provider's retention and training terms.
- An update to the policy page.

**Out of scope.** Generating explicit prose.

**Acceptance criteria.**
- On a test set of the user's own explicit passages, the critique refusal rate drops below 5%.
- The provider's paid-tier no-training terms are documented.
- The route is only active on projects with the flag.

**Depends on.** AI-03, AI-05.

### AI-18: On-device and Private Cloud Compute tier — *later*
**Goal.** Offer an "on-device only" mode (Apple's Foundation Models framework, and Private Cloud Compute where entitled) for small tasks, so privacy-maximal authors and offline use get some help at zero cost.

**In scope.**
- Capture filing, tags and short titles on the on-device model.
- Checking availability and falling back.
- An optional route to the Private Cloud Compute model if the bake-off shows sufficient quality.

**Out of scope.** Critique on the device.

**Acceptance criteria.**
- Works in airplane mode on a supported device.
- On unsupported devices the option is hidden.
- Context-size errors are handled by trimming.

**Depends on.** AI-05, AI-14.

### AI-19: Private reference images via Apple's Image Playground — *stretch (recommend not building unless Q4 says yes)*
**Goal.** Let an author generate private character and mood reference images for a world entry through Apple's system sheet, clearly labelled AI and never used for covers.

**In scope.**
- Presenting the Image Playground sheet from a world entry when AI and the feature are on.
- Storing the image with an AI label.
- Excluding it from exports by default.

**Out of scope.**
- Third-party image APIs.
- Covers.
- Maps.

**Acceptance criteria.**
- The feature cannot be reached with AI off.
- Images show a persistent "AI image" label.
- Exports omit AI images unless explicitly included.

**Depends on.** AI-01, iOS/macOS 27.

### AI-20: Map import from non-AI tools — *later (not AI)*
**Goal.** Let authors attach maps made in tools like Azgaar's Fantasy Map Generator (MIT) to the world, with pins linking to place entries.

**In scope.** Image or SVG import, pins linked to entries, and recommended-tool guidance.

**Out of scope.** Map generation.

**Acceptance criteria.**
- An Azgaar SVG export imports.
- Pins open their entries.

**Depends on.** World entries.

---

## 4. Open questions for the owner

1. **Q1. Does the first user, or the intended audience, write explicit sexual content or fan fiction that would need AI critique?** The answer decides whether AI-17, a second provider, is needed.
   - *Default:* no. Ship v1 with refusal handling and per-scene exclusion only.
2. **Q2. What AI budget per active author per month are you willing to absorb, and is AI part of a paid plan?**
   - *Default:* about a $1.50 cost cap per user, included in the paid plan and free during the beta.
3. **Q3. Should the assistant ever draft prose,** even as a separate, clearly labelled feature?
   - *Default:* never. That keeps every project eligible as "AI-assisted" at most and closes off the most controversial feature.
4. **Q4. AI art: cut, or private reference portraits only?**
   - *Default:* cut from v1. Revisit AI-19 only if the first user asks for it after hearing the trade-offs.
5. **Q5. Is the single "Writing assistant (AI)" row in Settings acceptable** as the only trace of AI for users who never opt in?
   - *Default:* yes.
6. **Q6. Legal review.** Get one check of the AI policy and the "Human-authored record" wording, including whether Carrel has EU AI Act Article 50 marking duties for AI notes it generates.
   - The dates for marking obligations conflict between sources: 2 December 2026 vs 2 February 2027 for existing systems [V2].
   - *Default:* store machine-readable AI origin on all AI text (AI-02 already does) and get a one-off review before public launch.
7. **Q7. Languages.** Is English-only acceptable for grammar (Harper) and the first prompts?
   - *Default:* yes for v1. Spelling and dictation follow the system languages.
8. **Q8. When AI is turned off, should existing AI notes be deleted or hidden?**
   - *Default:* hidden, with a "Delete all assistant notes" button.

---

## Appendix A: cost model (per active author per month)

Prices are Haiku 5.5 at $0.10 in / $0.01 cached in / $0.125 cache write / $0.50 out, and Sonnet 5.5 at $2 / $10 with batch at half price [V, Anthropic list prices]. Bedrock partner pricing may differ [A]. Usage figures are assumptions [A].

| Feature | Typical author usage | Tokens per call (in, cached + fresh / out) | Typical $ | Heavy (5x) $ |
|---|---|---|---|---|
| Coworking | 300 calls (20 sessions × 15) | 6K cached + 2K fresh / 300 | ~0.14 | ~0.70 |
| Ideation | 100 calls | 8K cached + 2K fresh / 800 | ~0.07 | ~0.35 |
| Chapter critique | 8 chapters | 10K cached + 30K fresh / 4K | ~0.04 | ~0.20 |
| Chapter summaries | 10 refreshes | 8K / 300 | ~0.01 | ~0.05 |
| Capture filing (later) | 60 captures | 3K / 100 | ~0.02 | ~0.10 |
| Deep read on Sonnet 5.5, batch (later) | 0.5 runs | 120K / 6K | ~0.08 | ~0.75 (2.5 runs) |
| Dictation | 60 min | on device | 0 | 0 |
| **Total** | | | **~$0.36** | **~$2.15** |

Spelling, grammar and voice notes are free because they run on the device. If a hosted transcription fallback were ever added, 60 minutes on Amazon Transcribe would cost $0.36 [V].

## Appendix B: plain-language AI policy (draft outline)

1. **Off unless you turn it on.** Carrel has no AI until you switch it on in Settings. Turning it off hides it again.
2. **What we send and when.** Only when you use an assistant feature: the passage you're working on, the world entries it mentions, and short chapter summaries. Never your whole library. Anything you mark "Keep this out of AI" is never sent. See exactly what was sent in the Activity log.
3. **Who processes it.** Our server forwards your request to [provider, e.g. Anthropic's Claude via Amazon Bedrock]. Retention is set to none, and the text is not stored by us or the provider after the reply (except where the provider keeps flagged content for safety; state the provider's actual terms) [V, Bedrock abuse detection keeps flagged traffic up to 30 days; confirm].
4. **Never used for training.** Not by us, and not by our providers, under their contract terms.
5. **Your words stay yours.** The assistant asks questions, offers options and leaves comments. It does not write your book. Anything it writes is marked as the assistant's, permanently, so you always know what's yours.
6. **Your proof.** Export a Human-authored record any time.
7. **Not AI:** spellcheck, grammar, dictation and voice notes run on your device and never leave it.
8. **Limits and cost:** a monthly allowance is included. We will never charge per use without asking.
9. **Changes:** we'll tell you before changing providers or terms, and you can turn AI off at any time.

---

## Sources

**Models, pricing and data terms**
- Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing.md
- Anthropic models overview: https://platform.claude.com/docs/en/about-claude/models/overview.md
- Anthropic API data retention: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- Anthropic usage policy: https://www.anthropic.com/legal/aup
- Amazon Ergo model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.md
- Ergo coverage: https://www.datacamp.com/blog/amazon-ergo
- Amazon model cards: https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-amazon.md
- Nova Micro model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-micro.md
- Nova 2 Lite model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-lite.html
- Nova 2 Lite price (aggregator): https://www.getmaxim.ai/bifrost/llm-cost-calculator/provider/bedrock/model/amazon.nova-2-lite-v1-0
- Nova content moderation: https://docs.aws.amazon.com/nova/latest/userguide/customizable-content-moderation.html
- Bedrock pricing: https://aws.amazon.com/bedrock/pricing/
- Bedrock data retention: https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html
- Bedrock abuse detection: https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.html
- Gemini pricing: https://aistudio.google.com/docs/pricing
- Gemini safety settings: https://aistudio.google.com/docs/safety-settings
- Gemini terms: https://aistudio.google.com/docs/terms
- OpenAI gpt-6-luna: https://developers.openai.com/api/docs/models/gpt-6-luna
- OpenAI pricing: https://developers.openai.com/api/docs/pricing
- OpenAI data controls: https://developers.openai.com/api/docs/guides/your-data
- OpenAI deprecations: https://developers.openai.com/api/docs/deprecations
- OpenAI usage policies: https://openai.com/policies/usage-policies/
- Mistral models: https://docs.mistral.ai/models
- Mistral pricing: https://mistral.ai/pricing
- Groq models: https://console.groq.com/docs/models
- Cerebras models: https://inference-docs.cerebras.ai/models/overview
- Together pricing: https://www.together.ai/pricing
- Fireworks pricing: https://fireworks.ai/pricing
- Artificial Analysis leaderboard: https://artificialanalysis.ai/leaderboards/models
- Artificial Analysis, Nova Micro providers: https://artificialanalysis.ai/models/nova-micro/providers
- Artificial Analysis, gpt-oss-120b providers: https://artificialanalysis.ai/models/gpt-oss-120b/providers
- OpenRouter pricing: https://openrouter.ai/pricing
- OpenRouter ZDR: https://openrouter.ai/docs/guides/features/zdr
- Vercel AI Gateway pricing: https://vercel.com/docs/ai-gateway/pricing
- Cloudflare AI Gateway pricing: https://developers.cloudflare.com/ai-gateway/reference/pricing/
- Creative-writing benchmark digest: https://buttondown.com/doroshenko/archive/ai-benchmark-digest-2026-06-01/

**Apple platforms**
- Foundation Models guide: https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models.md
- Foundation Models safety: https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output.md
- SystemLanguageModel: https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel.md
- PrivateCloudComputeLanguageModel: https://developer.apple.com/documentation/foundationmodels/privatecloudcomputelanguagemodel.md
- Foundation Models updates: https://developer.apple.com/documentation/updates/foundationmodels.md
- WWDC26 session 241: https://developer.apple.com/videos/play/wwdc2026/241/
- Apple developer forum thread: https://developer.apple.com/forums/thread/833642
- Apple Foundation Models tech report: https://arxiv.org/pdf/2507.13575v2
- Foundation Models adapter: https://developer.apple.com/apple-intelligence/foundation-models-adapter/
- Apple Intelligence: https://www.apple.com/apple-intelligence/
- UIKit Writing Tools behaviour: https://developer.apple.com/documentation/uikit/uiwritingtoolsbehavior.md
- AppKit Writing Tools behaviour: https://developer.apple.com/documentation/appkit/nstextview/writingtoolsbehavior.md
- SwiftUI Writing Tools behaviour: https://developer.apple.com/documentation/swiftui/view/writingtoolsbehavior(_:).md
- SpeechTranscriber: https://developer.apple.com/documentation/speech/speechtranscriber.md
- DictationTranscriber: https://developer.apple.com/documentation/speech/dictationtranscriber.md
- WWDC25 session 277: https://developer.apple.com/videos/play/wwdc2025/277/
- SFSpeechRecognizer: https://developer.apple.com/documentation/speech/sfspeechrecognizer.md
- SpeechAnalyzer vs Whisper benchmark: https://dev.to/tamizuddin/benchmarking-apples-speechanalyzer-api-vs-whisper-performance-accuracy-and-use-cases-in-the-wild
- NSSpellChecker: https://developer.apple.com/documentation/appkit/nsspellchecker.md
- UITextChecker: https://developer.apple.com/documentation/uikit/uitextchecker.md
- ImageCreator discontinued: https://developer.apple.com/news/?id=dz9wvq0r
- WWDC26 session 375: https://developer.apple.com/videos/play/wwdc2026/375/
- Image Playground revamp (MacRumors): https://macrumors.com/2026/06/08/apple-revamps-image-playground

**Transcription**
- Groq speech-to-text: https://console.groq.com/docs/speech-to-text
- Deepgram pricing: https://deepgram.com/pricing
- AssemblyAI pricing: https://www.assemblyai.com/pricing
- ElevenLabs API pricing: https://elevenlabs.io/pricing/api
- Amazon Transcribe pricing: https://aws.amazon.com/transcribe/pricing/
- Nova 2 Sonic model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.md

**Grammar**
- LanguageTool README: https://raw.githubusercontent.com/languagetool-org/languagetool/master/README.md
- LanguageTool HTTP server: https://dev.languagetool.org/http-server
- LanguageTool n-gram data: https://dev.languagetool.org/finding-errors-using-n-gram-data.html
- LanguageTool public API: https://dev.languagetool.org/public-http-api
- Harper README: https://raw.githubusercontent.com/Automattic/harper/master/README.md
- Automattic welcomes Harper: https://automattic.com/2024/11/21/automattic-welcomes-harper
- Grammarly developer portal: https://developer.grammarly.com/

**Disclosure rules, copyright and community attitudes**
- KDP AI content policy: https://kdp.amazon.com/en_US/help/topic/G200672390
- Authors Guild on KDP disclosure: https://authorsguild.org/news/amazons-new-disclosure-policy-for-ai-generated-book-content-is-a-welcome-first-step/
- Authors Guild Human Authored FAQ: https://authorsguild.org/human-authored/faq/
- Human Authored expansion: https://authorsguild.org/news/human-authored-certification-expands-to-all-authors/
- Authors Guild AI model clauses: https://authorsguild.org/advocacy/artificial-intelligence/ai-model-clauses/
- US Copyright Office Part 2 report: https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf
- Part 2 summary: https://www.copyright.gov/newsnet/2025/1060.html
- Registration guidance (2023): https://www.federalregister.gov/documents/full_text/xml/2023/03/16/2023-05321.xml
- Thaler v. Perlmutter (SCOTUSblog): https://www.scotusblog.com/cases/case-files/thaler-v-perlmutter
- Thaler cert denial (Holland & Knight): https://www.hklaw.com/en/insights/publications/2026/03/the-final-word-supreme-court-refuses-to-hear-case-on-ai-authorship
- Allen v. Perlmutter filing: https://www.copyright.gov/ai/docs/us-reply-brief-and-cross-motion-for-summary-judgment.pdf
- Royal Road AI policy: https://www.royalroad.com/blog/57
- Royal Road knowledge base: https://www.royalroad.com/support/knowledgebase/114
- OTW on AI and scraping: https://www.transformativeworks.org/ai-and-data-scraping-on-the-archive/
- Fan writers' attitudes to AI: https://arxiv.org/html/2506.18706v1
- NaNoWriMo shutdown: https://techcrunch.com/2025/04/01/nanowrimo-shut-down-after-ai-content-moderation-scandals
- BookBub author survey: https://insights.bookbub.com/how-authors-are-thinking-about-ai-survey/
- Publishers Weekly writers' attitudes: https://www.publishersweekly.com/pw/print/20251110/99019-new-report-examines-writers-attitudes-toward-ai.html
- Gothikana cover criticism: https://www.publishersweekly.com/pw/print/20240226/94388-tor-books-imprint-bramble-criticized-for-use-of-ai-generated-art-in-gothikana-cover-design.html
- AI covers and the Ockham awards: https://thespinoff.co.nz/books/20-11-2025/how-two-ai-book-covers-forced-the-publishing-industry-to-reckon-with-its-future
- Sudowrite Story Engine launch: https://gizmodo.com/sudowrite-launch-novel-writing-ai-software-story-engine-1850450016
- EU AI Act transparency (Ropes & Gray): https://www.ropesgray.com/en/insights/viewpoints/2026/08/102nfqm/you-talkin-to-me-operationalising-the-eu-ai-acts-transparency-obligations
- EU AI Act news (Mayer Brown): https://www.mayerbrown.com/en/insights/publications/2026/07/eu-ai-act-news-digital-omnibus-on-ai-new-guidance-on-risk-classification-gpai-and-transparency-obligations

**UX prior art and provenance**
- iA Writer Authorship: https://ia.net/writer/support/editor/authorship
- Markdown Annotations spec: https://github.com/iainc/Markdown-Annotations
- Grammarly Authorship: https://www.grammarly.com/authorship
- Grammarly Authorship support: https://support.grammarly.com/hc/en-us/articles/29548735595405
- Grammarly humanize test: https://www.plagiarismtoday.com/2025/11/06/how-grammarly-launders-ai-generated-content/
- Granola AI-enhanced notes: https://docs.granola.ai/help-center/taking-notes/ai-enhanced-notes
- How Sudowrite works: https://sudowrite.com/blog/how-sudowrite-works/
- Novelcrafter on OpenRouter: https://openrouter.ai/works-with-openrouter/novelcrafter
- Scrivener and AI: https://scrivener.tenderapp.com/help/kb/general/does-scrivener-use-ai
- IETF Proof of Process draft: https://datatracker.ietf.org/doc/html/draft-condrey-rats-pop
- Witnessd paper: https://arxiv.org/html/2602.01663v1
- C2PA specification: https://c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html
- Unicode note on embedded metadata in plain text: https://www.unicode.org/L2/L2026/26042-embedded-metadata-in-plain-text.pdf

**Images and maps**
- Black Forest Labs pricing: https://bfl.ai/pricing
- Nano Banana Pro: https://blog.google/innovation-and-ai/products/nano-banana-pro/
- Azgaar Fantasy Map Generator licence: https://raw.githubusercontent.com/Azgaar/Fantasy-Map-Generator/master/LICENSE

### Gaps (not verified, to close in AI-05)
- Whether Haiku 5.5 is on Bedrock, in which regions, and at what Bedrock price.
- Nova Lite, Pro and 2 Pro prices on the AWS page (the page was truncated in fetches).
- Mistral prices and fiction policy.
- Current EQ-Bench creative-writing scores for the small models.
- Whether `writingToolsBehavior = .none` removes the menu entry or only blocks edits.
- The Writing Tools delegate callbacks needed for attribution (D17).
- Whether Harper can be embedded through Swift FFI.
- Retention terms of the hosted speech vendors.
- How Nova behaves on adult fiction.
- Actual refusal rates on dark fiction for Haiku 5.5.

The web-search budget ran out before these could be checked.


---

# Verification addendum (2026-12-03)

A second pass re-checked the claims this report left unverified. Where a row below corrects the text above, the row wins.


Scope: the claims the architecture rests on (AI gateway, Opt-in rules, Cost rows and "Known unverified facts"), plus items 1–10 of the brief and the coordinator's "Model choice audit". Primary vendor pages were fetched on 2026-12-03 unless marked (V2 = secondary only).

Status key: **CONFIRMED**, **CORRECTED** (the report is wrong or materially incomplete), **STILL UNVERIFIED**.

## 1. Claim table

### 1a. Anthropic models and prices (item 1)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 1 | §0: "**Claude Haiku 5.5** ($0.10 in / $0.50 out per million tokens, $0.01 cached read, 1M-token context)"; D1: "for prompts up to 100K tokens" | CONFIRMED | $0.10 in / $0.50 out / $0.01 cache read / $0.125 5-min write / $0.20 1-h write for prompts ≤100,000 tokens. For prompts over 100K tokens: $0.50 / $2.50 / $0.05 read. 1M context, 128K output. Released 2026-10-07. Retirement not before 2027-10-07. | https://platform.claude.com/docs/en/about-claude/pricing ; https://platform.claude.com/docs/en/models/haiku-5-5/overview | None on price. See row 4 on tokens. |
| 2 | D1: "A cache read costs 10% of normal input, and a prefix as short as 512 tokens can be cached" | CONFIRMED | 0.1x for Haiku 5.5. Minimum cacheable prompt is 512 tokens, the same on Bedrock (explicit caching, up to 4 checkpoints, 5-min and 1-h TTL). | Haiku 5.5 overview; https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html | Bedrock supports **explicit** breakpoints only. Automatic `cache_control` is not supported on bedrock-runtime. Intent 041 already plans proxy-placed breakpoints. |
| 3 | D1: "Thinking can be turned off on Haiku 5.5 at effort `high` or below"; "Artificial Analysis lists a 189 s time to first token at *max* effort" | CONFIRMED | Bedrock card: "adaptive thinking is on by default and can be turned off … effort capped at high when thinking is disabled". Artificial Analysis (AA): Max 189.39 s time to first **answer** token. Other AA figures: xhigh 46.6 s, high 19.5 s, medium 10.5 s, **low 5.89 s**. AA has not measured a thinking-off variant. | Bedrock Haiku 5.5 card; https://artificialanalysis.ai/models/claude-haiku-5-5 | Intent 045's "first card under 2.5 s" target is reachable only with thinking **off**, and that latency is unmeasured. The bake-off (intent 043) must measure it. |
| 4 | D1: "Sonnet 5.5 costs $2 / $10 with a $0.10 cached read and 1M context … a whole manuscript (about 120K tokens)"; AI-11: "A 100K-word manuscript … under $1" | CORRECTED (token count) | Prices CONFIRMED: $2 / $10, cache read $0.10 (0.05x), 1M context, batch $1 / $5. The token estimate is wrong. Claude 4.7+ models use a tokenizer that yields "~30% more tokens", and 1M tokens ≈ 555k words, so a 100K-word manuscript is about **180K tokens**, not 120K. Sonnet 5.5 **cannot disable thinking** (`"between_tools"` only). | pricing page; https://platform.claude.com/docs/en/models/overview ; https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html | Intent 064 and the Cost row: re-estimate (§3). Intent 044's "under 100K" budget must count tokens with the target model's tokenizer, because a Haiku request over 100K is billed at 5x. |
| 5 | §2.4 item 8: "**Batch path** for the deep read, at half price [V]"; D12 "run as a batch at half price"; AI-11 | CORRECTED | Anthropic's 50% batch discount exists, but **(a)** the Message Batches API is **not ZDR-eligible** ("29-day retention; async storage required"), and **(b)** Bedrock lists **Batch: not supported** for both Haiku 5.5 and Sonnet 5.5. Message Batches is also unsupported on both Bedrock endpoints. A half-price batch with zero retention does not exist on any route the architecture allows. | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention ; Bedrock Haiku 5.5 and Sonnet 5.5 cards; https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock | **Decision at risk** (AI gateway and Cost rows; intents 064 and 041). |
| 6 | D1: "No current creative-writing leaderboard scores could be retrieved"; "Writing quality is unverified for every candidate" | CORRECTED | Both leaderboards are retrievable today and include some candidates. See the Model choice audit (§4). | https://eqbench.com/creative_writing.html ; https://www.llmreference.com/benchmark/lmarena-text-creative-writing | Intent 043 candidate list (§4). |

### 1b. Amazon Bedrock (item 2)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 7 | Gaps: "Whether Haiku 5.5 is on Bedrock, in which regions, and at what Bedrock price"; arch AI gateway row "Claude Haiku 5.5 on Amazon Bedrock" | CONFIRMED (availability), price V2 | Haiku 5.5 is on Bedrock. bedrock-runtime offers no in-Region option, only geo and global profiles. **EU geo profile `eu.anthropic.claude-haiku-5-5`**: from eu-central-1 (Frankfurt) it routes to Frankfurt, Stockholm, Milan, Spain, Ireland and Paris, and it can also be called from eu-west-1. Sonnet 5.5 has the same `eu.` profile. Regional and geo endpoints carry a **10% premium** over global (Anthropic docs), so EU Haiku costs about $0.11 / $0.55 / $0.011. The AWS price table did not render. Third parties list $0.10 / $0.50 / $0.01 / $0.125 for global (V2). Access is "See Access": Haiku 5.5 and Sonnet 5.5 are **not** in the "open to all Bedrock customers" list, so check the console model-access criteria. | Bedrock Haiku 5.5 card; https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy ; https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock ; V2: https://www.llmreference.com/model/claude-haiku-5-5/aws-bedrock | Intent 041: use `eu.` profiles and budget the 1.1x premium. Add an acceptance check that model access was granted. |
| 8 | D2: "Bedrock gives … a per-region retention mode of `none` [V]"; "Bedrock does not share data with model providers [V]" | CONFIRMED | `data_retention_mode: none`: "No request or response data is written to durable storage by AWS or shared with the model provider." It is set per Region at account or project level and applies to Messages, InvokeModel and Converse. "Amazon Bedrock does not share your content with model providers for any current mode." Only Fable 5.x models (and some OpenAI models) require retention. Haiku 5.5 and Sonnet 5.5 are not listed. At launch there is no console UI; it is set through the API. | https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html ; https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.html | Intent 041: set `none` in **each** EU Region of the profile (eu-central-1 as source), and add an SCP that denies other modes. |
| 9 | App. B item 3: "Bedrock abuse detection keeps flagged traffic up to 30 days; confirm" | CORRECTED | For Claude Haiku 5.5 and Sonnet 5.5 no model-specific retention applies. The 30-day retention covers Fable 5.x and OpenAI models only. The CSAM image check is the only universal exception, and Carrel sends text only. | abuse-detection page | Policy copy (intent 042 / AI policy): drop the 30-day caveat for the Bedrock Claude route. |
| 10 | D2: "If Haiku 5.5 is not offered in the needed region, use Anthropic's own API … with its no-retention default"; "Haiku 5.5 and Sonnet 5.5 are not among the 'Covered Models'" | CORRECTED (fallback) | Not-covered is CONFIRMED (Covered = Fable/Mythos). On the first-party API, conversation content is "not retained by default", but **flagged content may be kept up to 2 years**, true ZDR requires a sales arrangement, and `inference_geo` offers only `global` or `us`: there is **no EU inference**. | api-and-data-retention; https://platform.claude.com/docs/en/manage-claude/data-residency | The fallback is no longer needed, since Haiku has an EU profile on Bedrock. Intent 041 note ("If Haiku 5.5 is not on Bedrock there, use Anthropic's API") should say the fallback is non-EU. |

### 1c. Amazon's own models (item 3)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 11 | §0 / D1: "Amazon Ergo … launched on 2026-12-01 … a reasoning model built for coding and agent work. It always reasons … about 17 s before the first answer token"; "($1 / $3)" | CONFIRMED, with context | Launched 2026-12-01. Open-weight MoE: 1.1T total, 55B active. $1.00 / $3.00, cache read $0.03 (global). Bedrock says it runs at "over 400 output tokens per second". Marketed for "agentic coding and professional work". `reasoning_effort` accepts low…max, and **"none" returns 400**, so it always reasons. ZDR and ZOA on Bedrock. 1M context. Batch and Flex are available at the same rate. **EU: Global CRIS only, no EU geo profile.** AA (independent, on Amazon's API): **17.14 s** time to first answer token, 291 tok/s, Intelligence Index **38**. AA did not measure low effort. For comparison on the same AA metric: Haiku 5.5 medium 10.5 s, low 5.9 s. | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html ; https://artificialanalysis.ai/models/amazon-ergo | The verdict against Ergo for **inline** features holds: it always reasons, 17 s is measured, and it has no EU profile. "Too slow" does not apply to the async deep read, where Ergo is credible. See §4. |
| 12 | D1: "Nova Micro ($0.035 / $0.14) … text-only, a 128K context" | CONFIRMED | $0.035 / $0.14 (AA), 128K, text-only, EU geo profile, AA time to first answer token 1.26 s. Lifecycle date "EOL no sooner than Dec 05, 2025", status still Active. | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-micro.html ; https://artificialanalysis.ai/models/nova-micro | None. |
| 13 | D1: "Nova 2 Lite. About $0.30 / $2.50 [V2]" | CONFIRMED (V2) | $0.30 / $2.50 (AA; the AWS table did not render). 1M context. Reasoning is off by default and switchable. EU geo profile. AA non-reasoning time to first answer token 1.60 s. **"EOL no sooner than Dec 02, 2026"**, so it may now be retired at any time with notice. Prompt caching max 20K tokens, min 1K. | Nova 2 Lite card; https://artificialanalysis.ai/models/nova-2-0-lite | Intent 043: keep it as a candidate, but flag the lifecycle risk. |
| 14 | Gaps: "Nova Lite, Pro and 2 Pro prices" | STILL UNVERIFIED (prices) | Current Amazon list: Ergo-1.0, Nova 2 Lite, Nova Lite, Nova Micro, Nova Pro, Nova 2 Sonic, Nova 2.5 Sonic, embeddings, Canvas ("was"), Reel. **Nova Premier and Nova 2 Pro are not listed.** The AWS price table is JS-rendered and did not load. | https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-amazon.html | None (not candidates). |
| 15 | D6: "Nova Lite and Pro moderation can be customised [V2]" | CORRECTED (qualified) | Only Nova **Lite and Pro (v1)**, only "for customers with approved business use cases", via a custom-model deployment in **us-east-1 only**. Child-safety and privacy controls cannot be configured. Nova 2 Lite is not mentioned. | https://docs.aws.amazon.com/nova/latest/userguide/customizable-content-moderation.html | Held mature-route proposal: Nova is not an EU-compatible mature route. |
| 16 | D14: "Bedrock Nova Canvas (reportedly deprecated on 2026-09-30, unverified [V2])" | CONFIRMED (in substance) | The model list describes Canvas in the past tense ("Nova Canvas was Amazon's image generation model"). | model-cards-amazon | None (AI art cut). |

### 1d. Cheap-tier competitors (item 4)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 17 | D1: "Gemini 3.1 Flash-Lite ($0.25 / $1.50) and Gemini 3.8 Flash ($0.75 / $3.75, doubling on 2027-01-01)" | CONFIRMED, incomplete | Both prices CONFIRMED, including the doubling to $1.50 / $7.50 on 2027-01-01. The report missed **Gemini 3.5 Flash-Lite** ($0.30 / $2.50, July 2026), which AA treats as 3.1 Flash-Lite's successor ("deprecated and benchmarked less often"). Gemini 2.5 Flash-Lite ($0.10 / $0.40) is also still listed. AA time to first answer token: 3.1 Flash-Lite 6.08 s, 3.5 Flash-Lite 4.62 s (both reasoning). Paid-tier data is not used for training. Abuse logging is for "a limited period" with no number of days, and no ZDR statement was found. No Gemini on Bedrock (Gemma only). | https://aistudio.google.com/docs/pricing ; https://aistudio.google.com/docs/terms ; AA model pages; https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-google.html | Intent 043: replace 3.1 Flash-Lite with **3.5 Flash-Lite**. |
| 18 | D1: "It ties with OpenAI gpt-6-luna ($0.10 / $0.01 / $0.50)"; "Rejected … no AWS-native route" | CONFIRMED (price); CORRECTED (route) | gpt-6-luna costs $0.10 / $0.01 / $0.50 (cache write $0.125). Reasoning effort accepts **none**…max. 1.05M context. **gpt-6-luna is on Amazon Bedrock** (`openai.gpt-6-luna`, launched there 2026-09-22) at the same global price, but only through **US geo or Global CRIS: no EU profile**. OpenAI models on Bedrock keep classifier-flagged traffic up to 30 days unless the account is approved for ZDR. AA time to first answer token: non-reasoning 1.42 s, low 2.43 s, medium 4.77 s. gpt-5-nano costs $0.05 / $0.40. | https://developers.openai.com/api/docs/pricing ; https://developers.openai.com/api/docs/models/gpt-6-luna ; https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-luna.html ; abuse-detection; https://artificialanalysis.ai/models/gpt-6-luna | Arch AI gateway row and D1 "Rejected": the reason is wrong. The real difference is **EU residency** plus ZDR approval. Intent 043. |
| 19 | Gaps: "Mistral prices and fiction policy" | CORRECTED (price), policy STILL UNVERIFIED | Mistral Small 4 (v26.03): **$0.15 / $0.60**, 256K context, hybrid instruct/reasoning. "Mistral Small Creative" was **retired 2026-04-30**. Mistral's fiction content policy was not checked. | https://docs.mistral.ai/models/mistral-small-4-0-26-03 ; https://docs.mistral.ai/models | Intent 043: optional EU-vendor candidate. |

### 1e. Content policy (item 5)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 20 | D6: "Anthropic's usage policy prohibits depicting sexual acts and erotic chat, with no fiction exemption [V, Anthropic AUP]" | CONFIRMED | AUP (effective Nov 12, 2026), under "Do Not Generate Sexually Explicit Content": "Depict or request sexual intercourse or sex acts"; "Generate content related to sexual fetishes or fantasies"; "Engage in erotic chats". The section has no fiction or adult-business exception. "fiction" appears only as an exemption in the disinformation section ("This does not prohibit clearly disclosed parody, satire, or fiction"). | https://www.anthropic.com/legal/aup | None. Critiquing the author's own explicit scene remains [A]; the bake-off refusal test must measure it. |
| 21 | D6: "Gemini is the only provider checked that exposes adjustable sexual-content filters through its API (`off` / `block_only_high`) [V]" | CONFIRMED, with a caveat | The `sexually_explicit` filter can be set to `off`, `block_only_high`, etc. Default is "Off" for Gemini 2.5 and later. Child-safety protections cannot be adjusted. **However**, Google's Generative AI Prohibited Use Policy (updated 2024-12-17) still prohibits "Sexually explicit content -- for example, content created for the purpose of pornography or sexual gratification", with possible "exceptions … based on … artistic considerations". Lowering the filter does not change the policy. | https://aistudio.google.com/docs/safety-settings ; https://policies.google.com/terms/generative-ai/use-policy | Held mature-route proposal: Gemini lowers the *filter*, not the *policy*. Critique of explicit fiction is a grey area, not a licence. |

### 1f. Apple (item 6)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 22 | D4 / D17: "Apple Writing Tools is disabled in Carrel's editors (`writingToolsBehavior = .none`) [V]"; Gaps: "whether `.none` removes the menu entry"; arch "disabling Writing Tools in WKWebView" | CONFIRMED (API exists); menu hiding V2 | `WKWebViewConfiguration.writingToolsBehavior` exists (iOS 18+, macOS 15+). Apple's description of `.none` is "prevent the writing tools from modifying the text in the view". An Apple DTS engineer: "You can disable Writing Tools on your WKWebView by setting the writingToolsBehavior of your WKWebViewConfiguration to `.none`". A developer reports the option then no longer appears in the selection popup (V2). | https://developer.apple.com/documentation/webkit/wkwebviewconfiguration/writingtoolsbehavior ; https://developer.apple.com/documentation/uikit/uiwritingtoolsbehavior/none ; https://developer.apple.com/forums/thread/764462 | Intent 006 device check stays: verify that the menu entry disappears on macOS 26 and iOS 26. The D17 delegate-callback attribution stays [A]. |
| 23 | D16: "Small context: 4K tokens guaranteed, possibly 8K"; "Private Cloud Compute … new in OS 27 … 32K context, no stored prompts, free below 2M downloads, and a daily per-user quota … managed entitlement [V2]" | PARTLY CONFIRMED | `PrivateCloudComputeLanguageModel` is available from **iOS/macOS/watchOS 27.0**, and it needs a managed entitlement. It costs nothing ("no cloud API cost") for developers **in the App Store Small Business Program with fewer than 2M first-time downloads**. There are daily limits, and Apple says "Expanded access … will be available for a fee in the future". If the app passes the threshold, the developer must migrate within 6 months. The **32K context, the "no stored prompts" claim and guardrail configurability are STILL UNVERIFIED**: Apple exposes `contextSize` but publishes no number. The on-device model changes with iOS 26.4 and 27, and Xcode's Playground estimates usage against 4,096 tokens. | https://developer.apple.com/documentation/foundationmodels/privatecloudcomputelanguagemodel ; https://developer.apple.com/private-cloud-compute/ ; https://developer.apple.com/documentation/updates/foundationmodels | "Considered and not filed" (ai AI-18): add the Small Business Program condition, and note that the minimum OS of 26 means PCC reaches only OS 27 devices. |
| 24 | D14: "Apple's on-device `ImageCreator` API stops working in OS 27 [V]. The replacement is a system sheet" | CONFIRMED | Apple news 2026-06-11: ImageCreator "will no longer work in iOS 27, iPadOS 27, macOS 27, and visionOS 27 or later". It recommends presenting the Image Playground sheet "or … another image generation service". | https://developer.apple.com/news/?id=dz9wvq0r | None (AI art cut). |

### 1g. Disclosure rules (item 7)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 25 | D8 / D13: "KDP counts brainstorming as 'AI-assisted', which needs no disclosure, but AI-written text as 'AI-generated' even after heavy edits [V]" | CONFIRMED | KDP: "AI-generated content [is] text, images, or translations created by an AI-based tool", and stays AI-generated "even if you applied substantial edits afterwards". AI-assisted means you created the content and used AI "to edit, refine, error-check, or otherwise improve" it, or only to brainstorm. "You are not required to disclose AI-assisted content." | https://kdp.amazon.com/en_US/help/topic/G200672390 | None. |
| 26 | D13: "KDP's disclosure is internal and not shown to readers [V]" | STILL UNVERIFIED | The current KDP page does not say whether the disclosure is shown to customers. | same | Intent 065 copy: don't assert it. |
| 27 | D8: Authors Guild "allows high-level brainstorming and outlining … treats using AI to develop characters and plot as against its spirit … de minimis"; D13: "free for members, $10 per title otherwise" | CONFIRMED, and it bites | Brainstorming and outlining are acceptable only "at a very high level". Using AI "to develop characters and plot" is outside the programme's intent "even if no AI text appears". AI-generated or modified text must be "a small or trifling amount". Members certify free. Non-members pay $10 per title. The programme is open to all authors of US-published books (UK through the Society of Authors). | https://authorsguild.org/human-authored/faq/ | **Decision at risk**: the ideation templates in intent 045 ("What does [character] want in this scene?", options, "What could go wrong here?") are character and plot development. Intent 065's mapping must not tell an author who used ideation that the work fits Human Authored. |
| 28 | Q6: "The dates for marking obligations conflict between sources: 2 December 2026 vs 2 February 2027 for existing systems [V2]"; arch "EU AI Act marking dates" | CORRECTED (V2) | Article 50 has applied since **2 Aug 2026**. The AI Omnibus is Regulation (EU) 2026/1744, in force 27 July 2026. Article 50(2) machine-readable marking of synthetic output (including **text**) applies to **new** systems from 2 Aug 2026, and to generative systems already on the market before then from **2 Dec 2026**. No source found gives 2 Feb 2027. Law-firm sources only; the Official Journal text was not fetched. | https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force ; https://www.ropesgray.com/en/insights/viewpoints/2026/08/102nfqm/you-talkin-to-me-operationalising-the-eu-ai-acts-transparency-obligations | Carrel launches after both dates, so marking applies **from launch**, not later. Intents 065, 046 and 047 and the legal review: AI notes, comments and any AI-origin text in exports need machine-readable marking. The `origin` mark helps, but exports (.docx, EPUB, Markdown) must also carry it. |
| 29 | D13 / D14: US Copyright Office: "Prompt-only images are not copyrightable"; "requires AI-generated material to be disclaimed in registrations [V]" | CONFIRMED (Part 2); disclaimer from 2023 guidance not re-fetched | Part 2: "the mere provision of prompts" is insufficient for authorship. Using AI "to assist in the process of creation" does not bar protection, which depends on the human's expressive contribution. The summary page does not restate the disclaimer duty; that comes from the 2023 registration guidance, which the report cites. | https://www.copyright.gov/newsnet/2025/1060.html | None. |

### 1h. Harper (item 8)

| # | Claim as stated (section) | Status | What is actually true | Source | Impact |
|---|---|---|---|---|---|
| 30 | D11: "**Harper**, which is Apache-2.0, Rust, offline and English-only [V]. It is embedded through a Rust static library … [A]"; intent 054: "Whether a usable Harper WASM build exists is unverified" | CONFIRMED / CORRECTED | The LICENSE is Apache-2.0. "Harper currently only supports English." **`harper.js` (WebAssembly) is published on npm** (v3.2.0, Apache-2.0). The npm package's unpacked size is **95.8 MB**, which bundles several builds; the size of the WASM actually shipped is **STILL UNVERIFIED**. | https://raw.githubusercontent.com/Automattic/harper/master/LICENSE ; https://raw.githubusercontent.com/Automattic/harper/master/README.md ; https://registry.npmjs.org/harper.js/latest | Intent 054: the WASM build exists, so remove "unverified" and keep the spike to measure bundle size and load time in WKWebView. |

### 1i. Other [A] or [V] items checked or not

| # | Claim as stated (section) | Status | Note |
|---|---|---|---|
| 31 | D2: "OpenAI shuts down whisper-1 and the gpt-4o transcribe models on 2027-02-26" | STILL UNVERIFIED | Not re-fetched (not decision-relevant). |
| 32 | D2: OpenRouter 5.5% fee; Vercel no markup + ZDR; Cloudflare no ZDR | STILL UNVERIFIED | Not re-fetched (rejected alternatives). |
| 33 | D15: Amazon Transcribe $0.006/min; gpt-transcribe ~$0.0045/min | STILL UNVERIFIED | Not re-fetched (no hosted transcription in v1). |
| 34 | D1: "gpt-oss-120b scores 4 on the Artificial Analysis index" | STILL UNVERIFIED | Not re-fetched. EQ-Bench creative writing ranks gpt-oss-120b near the bottom (Elo 956). |
| 35 | Gaps: "Actual refusal rates on dark fiction for Haiku 5.5" | STILL UNVERIFIED | Only the bake-off can settle it. Bedrock bills a refusal that arrives before any output in some categories (`bio`, `frontier_llm`), but not `general_harms` (Bedrock Anthropic model-cards page). |

## 2. Model choice audit

The owner suspects the Haiku pick is biased: the original researcher and this verifier are both Claude models. This audit treats the suspicion as live, gives the evidence rather than a defence, and names no default.

### 2.1 What evidence the report actually had for Haiku

It was **thin, and none of it was about fiction quality.** The report's own words are "Writing quality is unverified for every candidate". The grounds it gave for Haiku 5.5:
- **price**, a tie with gpt-6-luna, which the report acknowledged;
- **prompt caching**, which luna and Gemini also have;
- **an "AWS-native route"**, a reason that is partly wrong now because luna is also on Bedrock;
- **thinking can be turned off**, which luna (`none`) and Nova 2 Lite (off by default) also allow.

The one advantage that survives verification is **structural**. Among the low-cost models on Bedrock, Haiku 5.5 is one of only three with an **EU geo profile** and `retention: none` with no ZDR approval needed; the other two are Nova 2 Lite and Nova Micro. That is a hosting and compliance argument, not a quality argument.

Independent evidence on fiction quality now available cuts **against** Haiku in the cheap tier (§2.2). Both available benchmarks score **prose generation**, which Carrel never does. Carrel needs questions, short notes and editorial critique, and no public benchmark measures those. So the evidence is suggestive at most, not decisive.

### 2.2 Candidates

Prices are USD per 1M tokens (input / output, cache read). TTFAT is Artificial Analysis time to first answer token (prose-length prompts, vendor API). Arena = LMArena Creative Writing Elo (Oct–Nov 2026 board, via llmreference.com; rank out of about 416). EQ = EQ-Bench Creative Writing v3 Elo (page viewed 2026-12-03; judged by **Claude Sonnet 4.6**, a possible same-family bias towards Claude models).

| Model | Vendor positioning | Price | Latency (AA TTFAT) | Context | Fiction content policy | Zero retention / EU | Independent fiction evidence |
|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | "high-volume, latency-sensitive tasks such as classification, extraction, and routing" | 0.10 / 0.50 (0.01); >100K prompt: 5x | low 5.9 s, medium 10.5 s; thinking-off not measured | 1M | AUP bans sexual content, no fiction exception | Bedrock `none`; **EU geo** | Arena **1336 (#185)** at High. Not on EQ-Bench. |
| Claude Sonnet 5.5 | "best combination of speed and intelligence" | 2 / 10 (0.10) | low 3.8 s, medium 4.6 s; thinking cannot be fully off | 1M | as above | Bedrock `none`; **EU geo** | Arena **1468 (#14)** at xHigh. Not on EQ-Bench. |
| Amazon Ergo-1.0 | "agentic coding and professional work" | 1 / 3 (0.03) | **17.1 s** (default effort; always reasons) | 1M | Amazon AUP, not checked | ZDR on Bedrock; **global only, no EU geo** | None found. AA Intelligence Index 38 (general, not fiction). |
| Amazon Nova 2 Lite | "simple automation, document processing, customer support" | 0.30 / 2.50 (V2) | non-reasoning 1.6 s | 1M | moderation customisation not offered for Nova 2 | Bedrock `none`; **EU geo**; EOL-eligible after 2026-12-02 | Arena **1292 (#226)** |
| Amazon Nova Micro | "summarization, translation, classification" | 0.035 / 0.14 | 1.26 s | 128K | – | Bedrock; **EU geo** | None |
| Gemini 3.5 Flash-Lite | cost-efficient Flash-Lite | 0.30 / 2.50 (0.03) | 4.6 s | 1M | filters can be off; Prohibited Use Policy bans porn | paid data not used for training; limited abuse logging; no ZDR found; not on Bedrock | Arena **1421 (#53)**; EQ **1559** |
| Gemini 3.1 Flash-Lite | (deprecated per AA) | 0.25 / 1.50 (0.025) | 6.1 s | – | as above | as above | Arena **1401 (#76)** (Preview) |
| Gemini 3.8 Flash | Flash | 0.75 / 3.75 → **1.50 / 7.50 from 2027-01-01** | not fetched | – | as above | as above | Arena **1489 (#8)**; EQ **1744** |
| gpt-6-luna | "most efficient model for focused, high-volume tasks" | 0.10 / 0.50 (0.01) | none 1.4 s, low 2.4 s, medium 4.8 s | 1.05M | OpenAI policy, not re-checked | OpenAI: 30-day abuse logs unless ZDR approved. Bedrock: **US or global only**, flagged traffic 30 days unless ZDR | Arena **1363 (#115)** at Max; predecessor gpt-5.6-luna EQ **1831** |
| gpt-6.1-terra (mid) | mid tier | 1 / 5 (0.05) | not fetched | – | as above | as above | Not found. gpt-5.6-terra: Arena 1413, EQ 1856. |
| Mistral Small 4 | hybrid instruct/reasoning | 0.15 / 0.60 | not fetched | 256K | not checked | EU vendor; retention terms not checked | Not found (Mistral Medium 3.5: Arena 1374) |
| Fiction-specialist products | Sudowrite: own **Muse 1.5** plus Claude 3.7 Sonnet ("Excellent") and GPT-4o mini ("Basic"); NovelAI: **Xialong**, a GLM-4.6 fine-tune; Novelcrafter: bring-your-own model, no current recommendation | – | – | – | – | – | Sudowrite's Muse models appear on EQ-Bench (muse-spark 1.1–1.3 about 1906–1928, muse-wonder 2007), but none is available as a third-party API. |

Sources: AA model pages (artificialanalysis.ai/models/…); https://www.llmreference.com/benchmark/lmarena-text-creative-writing ; https://eqbench.com/creative_writing.html ; https://write.helpkit.so/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/prose-modes--models/2X5FuivhsbwUiMNym5eUqm ; https://docs.novelai.net/en/text/models ; vendor pages cited in §1.

Reading:
- In the low-price tier ($0.10–0.30 input), independent prose-preference evidence ranks **Gemini 3.5 / 3.1 Flash-Lite above gpt-6-luna, which ranks above Haiku 5.5, which ranks above Nova 2 Lite.**
- At mid price, **Gemini 3.8 Flash** (until its price doubles) and **Sonnet 5.5** lead.
- These boards score prose generation, so they do not settle which model asks the best questions or writes the best critique.
- On latency for inline use, models that can switch reasoning fully off are fastest: luna about 1.4 s, Nova 2 Lite about 1.6 s. Haiku's thinking-off latency is unmeasured.

### 2.3 Claims against Ergo and Nova: verified vs unverified

- **Verified:**
  - Ergo always reasons ("none" returns 400).
  - Ergo has a 17.14 s time to first answer token on Amazon's API (independent: AA).
  - Ergo is marketed for coding and agents.
  - Ergo costs $1 / $3.
  - Ergo has no EU geo profile.
  - Nova Micro: price, 128K context, text-only.
  - Nova 2 Lite: price (AA), 1M context, reasoning switchable.
  - Nova customisable moderation covers only Nova v1 Lite and Pro, on approval, in us-east-1.
- **Unverified or unfair as framed:**
  - Ergo's latency at **low** effort has not been measured.
  - Calling Ergo "too slow" is irrelevant for the **async deep read**. There it is cheaper than Sonnet 5.5 (about $0.20 vs $0.42 per 100K-word run) and scores higher on AA's general index than Sonnet 5.5 at medium (38 vs 31).
  - No fiction-quality evidence exists for Ergo either way.
  - Nova 2 Lite's low Arena score (1292) is the only fiction evidence against it.
  - The report's latency comparison was asymmetric: Haiku at *max* effort (189 s) was used to argue for low effort, while Ergo was quoted at default effort.

### 2.4 Neutral shortlist for the blind bake-off (intent 043)

No default is named. Each model is tested at its fastest setting for inline features and at a moderate setting for critique.

- **Inline features (ideation, coworking, capture routing):**
  - Claude Haiku 5.5, thinking off and low;
  - gpt-6-luna, `none` and low;
  - Gemini 3.5 Flash-Lite;
  - Nova 2 Lite, non-reasoning;
  - Mistral Small 4, optional EU-vendor control.
- **Chapter critique and deep read:**
  - Claude Sonnet 5.5, low and medium;
  - Gemini 3.8 Flash (note the 2027 price);
  - Amazon Ergo-1.0, low;
  - gpt-6.1-terra;
  - the inline winner at higher effort.
- **Record for every candidate:**
  - EU-residency status (EU geo profile, global only, or another vendor);
  - zero-retention status;
  - refusal count on the first user's darkest material.

These are hard filters the owner may weight differently from quality. Today only the Claude and Nova models satisfy "Bedrock + EU geo + retention none" with no extra approval.

**Audit conclusion.** The Haiku pick rested on price, hosting and caching, not on any evidence of fiction quality. The independent creative-writing evidence that now exists ranks Haiku 5.5 **below** Gemini Flash-Lite and gpt-6-luna in its price tier. That evidence measures prose generation, which Carrel deliberately avoids, so it is not decisive. Haiku's real, verified advantage is compliance plumbing: an EU geo profile on Bedrock with `retention: none`. The architecture should call Haiku the **initial plumbing route**, not the "primary model", and let the blind bake-off pick the model. Ergo is correctly excluded from inline features, but it belongs in the deep-read bake-off.

## 3. Cost recomputation (item 9)

The report's own usage assumptions (App. A) are applied at verified prices. The EU geo endpoint adds 1.1x. Each coworking session is assumed to need one 5-minute cache write.

| Feature (report's usage) | Typical | Heavy (5x) |
|---|---|---|
| Coworking 300 × (6K cached + 2K fresh / 300 out), plus 20 cache writes | $0.138 | $0.69 |
| Ideation 100 × (8K cached + 2K / 800) | $0.068 | $0.34 |
| Chapter critique 8 × (10K cached + 30K / 4K) | $0.041 | $0.20 |
| Summaries 10 × (8K / 300) | $0.010 | $0.05 |
| Capture filing 60 × (3K / 100) | $0.021 | $0.10 |
| Haiku subtotal × 1.1 EU | **$0.305** | **$1.53** |
| Deep read, Sonnet 5.5 **on-demand** (no ZDR batch exists), 100K words ≈ 180K tokens in / 6K out = $0.42 per run × 1.1; 0.5 runs typical, 2.5 heavy | $0.23 | $1.16 |
| **Total** | **≈ $0.54** (report: $0.36) | **≈ $2.69** (report: $2.15) |

Caveats:
- If Haiku runs with thinking on rather than off, output tokens could multiply. That is unmeasured.
- The report's own Appendix A total ($0.36 typical) does not match its §0 range of $0.30–0.60.

**Does the ~$1.50 cap still make sense?**
- For typical use, yes: there is about 3x headroom.
- For heavy use, no: the interactive features alone reach about $1.53, and deep reads push the total to about $2.7.
- Recommendation: either keep $1.50 for **interactive** features and meter the deep read separately (for example one included run per month, with a pre-flight estimate as intent 064 already plans), or raise the single cap to about $3.
- The intent 064 acceptance criterion "100K-word run under $1" still holds at about $0.46.

## 4. Decisions at risk

1. **Deep read "batch at half price"** (arch AI gateway and Cost rows; intents 064 and 041). There is no zero-retention batch: Bedrock has no batch for Haiku or Sonnet 5.5, and Anthropic's batch keeps data 29 days.
   - Change intent 064 to an on-demand job run by the gateway with `retention: none`.
   - Drop the Notes line "Bedrock batch needs S3…".
   - Re-estimate at about $0.46 per 100K-word run.
   - Add Ergo-1.0 as a deep-read bake-off candidate.
2. **"Primary route is Claude Haiku 5.5"** (arch AI gateway row; intents 041 and 043). The evidence does not support calling it the primary model on quality.
   - Reword the row to "initial plumbing route (Haiku 5.5, `eu.` Bedrock profile); the bake-off decides".
   - Fix the rejected-alternatives cell: "Amazon Ergo (always reasons, 17 s first answer; not for inline)".
   - Update intent 043's candidates per §2.4: replace Gemini 3.1 Flash-Lite with 3.5 Flash-Lite; add Gemini 3.8 Flash, Ergo, gpt-6.1-terra and optionally Mistral Small 4; note the Nova 2 Lite lifecycle risk and that Sonnet 5.5 cannot turn thinking off.
   - Add a per-candidate "EU residency / ZDR" column.
3. **The gpt-6-luna rejection reason is wrong** (ai D1; intent 043): luna *is* on Bedrock. The true trade-off is that it is US or global only, with 30-day flagged-traffic retention unless ZDR is approved.
4. **Cost row and $1.50 cap** (arch Cost row; intent 041): typical is about $0.54, not $0.36, and heavy is about $2.7, not $2.
   - Keep $1.50 for interactive features and meter the deep read separately, or raise the cap to about $3.
   - Fix token estimates for the newer tokenizer: about 1.8 tokens per English word.
5. **Bedrock route details** (intent 041):
   - Use `eu.anthropic.claude-haiku-5-5` from eu-central-1, with a 1.1x price premium.
   - Set `data_retention_mode: none` by API in every source Region, and add an SCP.
   - Check model access: Haiku and Sonnet 5.5 are not "open to all".
   - Use explicit cache breakpoints only.
   - The Anthropic-API fallback has **no EU inference** and keeps flagged content up to 2 years, so mark it as non-EU or drop it.
   - Remove the 30-day abuse-retention caveat from the policy copy for this route.
6. **EU AI Act Art. 50(2)** (arch "Known unverified facts"; intents 065, 046, 047 and the legal review): marking already applies to new systems, so it applies from Carrel's launch. Plan machine-readable marking of AI output in the app and in exports, not only an internal `origin` mark.
7. **Authors Guild vs ideation** (intents 045 and 065): AI help with "characters and plot" is outside Human Authored even when no AI text is used.
   - Intent 065's mapping must say that using Ideas or Coworking on character or plot likely rules out Human Authored certification.
   - Consider telling the author this in the consent sheet (intent 042).
8. **Mature route** (held proposal; ai D6): lowering Gemini's filters does not lift Google's ban on pornographic content, and Nova moderation customisation is US-only, v1-only and needs approval. Neither is a clean mature route.
9. **Intent 045 latency target (<2.5 s)**: achievable only with reasoning fully off. Haiku thinking-off latency is unmeasured (low effort is 5.9 s on AA). Make it a bake-off measurement.
10. **Intent 054**: harper.js (WASM) exists, so drop "unverified" and keep the size and load spike.

## 5. Search budget

**8 of 40** WebSearch calls used. All other checks were direct page fetches (WebFetch or a headless browser).
