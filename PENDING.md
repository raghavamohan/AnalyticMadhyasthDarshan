# Pending work

This is the **only** project backlog. Plans, review notes, and implementation
docs keep design, history, and how-to. They do not keep a second remaining-work
table.

Last full review: 15 October 2026 against `master` `a6f82bff` and live
[analyticmadhyasthdarshan.org](https://analyticmadhyasthdarshan.org). Row statuses
spot-checked on 29 December 2026 against `master` `b2ada2cc` and the live site.

Editorial follow-ups added on 26 September 2026 from the
[studies readability review](docs/studies-readability-review-2026-09-26.md);
landing-page consistency, philosophical orientation, in-reader comprehension/path
scaffolding, and study readability rollout (Phases 1–4) completed on 17 October 2026.

CI R1–R8 completed on 27 September 2026 after the public and isolated deployed acceptance exercises.

Status: **pending** (not started), **partial** (started, unfinished),
**later** (needed, not this cycle), **deferred** (do not start unless a stated
gate is met).

Within each category, rows are ordered **P1 → P2 → P3**, and within a
priority **pending / partial → later → deferred**. That order is the work
order. Cross-links stay in the owning category (for example field RUM is
`UX-06`, not a second Infrastructure row).

When an item is finished, remove the row and add a one-line note under
**Done in the same registers**. Do not leave a stale copy in a subdirectory.

## Next

1. Accept wording and check timed delivery of the revised Start here audio transcripts, beginning with
   [Why Humans Are Not Just Material](Audio/Why-Humans-Are-Not-Just-Material/en/transcript.md)
   (`AUD-01`).
2. Website next: accept the deployed smaller sign-in/recovery scope (`AUTH-02` / `UX-05`) and complete the remaining reader-comprehension exercises across `UX-08` and `ST-READ-01`–`ST-READ-03`. Contributions retain GitHub sign-in; discussions retain email sign-in. The full `AUTH-01` migration is deferred unless explicitly resumed. `UX-04`/`UX-06` remain later.
3. `TR-PILOT` (listen through the five-video transcription pilot).

YouTube (`YT-01`) is planned and is not in this cycle.

## Website

Design and evaluation matrix:
[docs/website-improvement-plan.md](docs/website-improvement-plan.md).

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| AUTH-02 | P1 | partial | Smaller sign-in improvements deployed with D1 migration `0003_magic_return.sql`; active Worker fingerprint, live confirmation page and 13 production read-only checks verified on 27 September 2026. Remaining: accept the real email/GitHub return flows. See [contributor reliability](docs/contributor-reliability.md). |
| UX-05 | P1 | partial | Account-scoped contributor/discussion draft recovery implemented; local Windows Chromium and Playwright WebKit desktop/narrow viewport, mobile/touch emulation and keyboard checks passed. Remaining: deployed recovery acceptance with an agreed test mailbox/account, including expiry, cancellation, reply recovery and real Safari/iOS checks. No unified-account cutover is planned. |
| UX-04 | P1 | later | Device/AT matrix (Safari/iOS, Firefox, TalkBack/VoiceOver/NVDA). Mobile read-aloud shipped; that does not close the evaluation. |
| UX-06 | P1 | later | The analytics token fix ([PR #589](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/589)) went live on 29 December 2026; no reader visits were recorded from mid-September until then. Once enough new visits have accumulated: fresh Cloudflare RUM sample, segmented by catalog / large reader / search / portal and mobile / desktop. Saved baseline is still 30 August 2026 (45 views, catalog LCP p75 2.6 s, TTFB 1.3 s, CLS p75 1.0, INP p75 0). That sample predates `amd-site` cutover. Live catalog HTML is Worker-served (`cfOrigin` 0). Investigate CLS/INP before optimizing. Re-run `python Scripts/_cloudflare_performance.py --export-rum-baseline`. Related: `CF-PDF-CACHE`. |
| AUTH-01 | P1 | deferred | Full [unified email sign-in migration](docs/unified-email-sign-in-plan.md), including email-owned contributions, website review replies/corrections and OAuth retirement. Owner chose the smaller existing-login scope on 27 September 2026. Start only on an explicit decision to resume. |
| UX-08 | P2 | partial | Landing-page consistency and philosophical orientation (Phases 1 & 2) completed on 15 October 2026: all 28 studies represented across the 5-stage `#start-here` path, canonical titles/links/statuses and `proposal-registry.json` synced, legacy `"sepia"` theme and initial scroll-spy state fixed, and the 5-stage path plus `#approach` explicitly framed around why finite bodily needs versus continuous *jeevan* needs turn physicalism into open-ended material accumulation and how systematic study (*adhyayan*) → realisation (*anubhav*) grounds definite values and shared prosperity (*samriddhi*). Remaining: a brief reader exercise asking a newcomer where to begin and why, and a returning reader to find a known title and passage. The notes readers send from study pages (`UX-09`) show which passages are hard, but do not replace this exercise; see the [readability review](docs/studies-readability-review-2026-09-26.md#7-homepage-and-reader-improvements). |
| UX-07 | P2 | partial | **Phase 3 (In-Reader Comprehension & Path Orientation)** completed on 15 October 2026: expanded `Studies/glossary.json` with 21 core realisation, evaluation, value, and prosperity terms (*anubhav*, *adhyayan*, *shravan*, *manan*, *sakshatkar*, *bodh*, *samyama*/*sanyam*, *upasana*, *jagruti*, *priya–hita–labh*, *nyaya–dharma–satya*, *ruchi-mulak*, *mulya-mulak*, *eshana*, *samriddhi*, *sadupayog*, *avartansheel*, *akhand samaj*, *sarvabhaum vyavastha*, *abhay*, *ahar–vihar*) and synced inline tooltip wrappers across all 38 tracked reader HTML files; added reading-time cues (`~N min read`), a persistent 5-stage `.reader-path-context` banner in `.reader-opening`, and stage/next-stage progression links in `.reader-ending` for direct/search arrivals; and aligned `Studies/start-here.json` (`/api/start-here`). Remaining later items: optional argument routes and public reference-library browser; see the [readability review](docs/studies-readability-review-2026-09-26.md#7-homepage-and-reader-improvements). |
| WEB-P6 | P3 | deferred | Optional semantic retrieval. Start only if lexical search shows unmet need. |

## Audio

How-to: [docs/start-here-audio-plan.md](docs/start-here-audio-plan.md).
Drafts: [Audio/README.md](Audio/README.md).

`AUD-04` (registry and Listen player) may start in parallel with author review.
Recording (`AUD-03`) waits on `AUD-01` and `AUD-02`.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| AUD-01 | P1 | partial | Revision 3 editorial review against the current studies completed on 26 September 2026; [all five scripts](Audio/README.md) revised for coverage, accuracy, and spoken clarity. Remaining: author wording acceptance, pronunciation, and a timed read to confirm 4–5 minutes. Start with the Human episode. |
| AUD-02 | P1 | pending | Confirm recording language and human versus AI narration. |
| AUD-04 | P1 | pending | Audio registry, R2 delivery, and Start here Listen player. `Scripts/audio-pipeline.json` is not implemented. May proceed in parallel with `AUD-01`. |
| AUD-03 | P1 | pending | Record the Human pilot, time it, and align the transcript. No recording exists yet. After `AUD-01` and `AUD-02`. |
| AUD-05 | P2 | pending | Record the remaining four episodes after the pilot is accepted. |

## YouTube

How-to: [docs/youtube-channel-plan.md](docs/youtube-channel-plan.md).

Weekly current-affairs series. Separate from Start here audio (`AUD-*`) and
from catalog studies. `coexistentialism.org` is the public door; studies stay
on analyticmadhyasthdarshan.org.

`YT-02` waits on `YT-01`. `YT-03` stays deferred until at least four episodes
are public.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| YT-01 | P2 | pending | Create the YouTube channel: name, art, About, and website `https://coexistentialism.org`. Confirm the spoken language before recording. |
| YT-02 | P2 | pending | Publish the first episode in the plan's format, with one primary study URL on analyticmadhyasthdarshan.org. After `YT-01`. |
| YT-03 | P3 | deferred | Thin channel home on coexistentialism.org, and a light Watch link from the cited study. Start only after four published episodes. Do not clone the catalog or embed YouTube in study readers. |

## CI

How-to: [.github/CI-IMPLEMENTATION.md](.github/CI-IMPLEMENTATION.md).
Operating contract: [.github/CI.md](.github/CI.md).

R1–R8 completion and its public/deployed acceptance receipts are recorded in
the implementation document above.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| CI-NOTIFY | P2 | partial | The `Portal notifications` workflow (`.github/workflows/portal-notify.yml`) failed at startup on every run from 22 to 29 December 2026, because GitHub now [blocks `pull_request_target`](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target#default-policy-for-pull_request_target) in public repositories by default. No portal pull request merged in that time, so no email was missed. The workflow now uses `pull_request`. What is left: when the next portal pull request merges, check that its run logs `Notify response` with `"success":true`. |
| CI-RENDERER | P3 | later | LibreOffice 26.8, which builds the deck PDFs, gets fixes until June 2027 ([release plan](https://wiki.documentfoundation.org/ReleasePlan)). Before then move to the next supported release, as described in [CI.md](.github/CI.md#candidate-gates-and-rendering-environment). The previous version ran a month past its support because nothing recorded the date. |
| CI-DEPS | P3 | later | Three Dependabot alerts stay open; none can be reached here. **KaTeX** (1, low): the fix, 0.18.2, changes the markup of every formula, so take it with the next Puppeteer and Chrome upgrade, which re-renders all PDFs anyway. Update the portal copy in the same change. **Pillow** (2, `ImageMath`): no fixed release exists and nothing here uses `ImageMath`; raise the pin in both requirements files when one appears. The two **extract-zip** alerts were dismissed on 30 December 2026: GitHub compares only the name and version, and `Scripts/vendor/extract-zip-guard` refuses the symlinks they describe (`_test_extract_zip_guard.py` checks it). GitHub does not report a fix for a dismissed alert, so at each package update check whether the original package has a fixed release, and go back to it then. |

## API

How-to: [docs/public-api-improvement-plan.md](docs/public-api-improvement-plan.md),
[docs/api-operations.md](docs/api-operations.md).

Phases 1–3 are implemented. Hourly read-only synthetics run.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| API-SMOKE | P1 | pending | Authenticated production write smoke with an agreed disposable GitHub record and authorized mailbox. |
| API-P4 | P3 | deferred | Versioning, ETags, generated clients. Start only when a real non-browser client depends on the API. |
| API-A2A | P3 | deferred | A2A task protocol. No work until a stateful agent task cannot be an MCP read or ordinary HTTP request. |
| API-OAUTH | P3 | deferred | Agent OAuth authorization server. Separate from human GitHub OAuth. Not needed for a store app. |

Website `DIS-01` discussion preference routes are complete (see Done below). The first
30-day Analytics Engine SLO snapshot is
[infra/amd-api-metrics-baseline.json](infra/amd-api-metrics-baseline.json)
(`CF-SLO`).

## References

How-to:
[References/CLOUDFLARE-R2-MIGRATION-PLAN.md](References/CLOUDFLARE-R2-MIGRATION-PLAN.md).

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| REF-AA | P1 | partial | *Avartansheel Arthshastra* (AA) is mirrored as [`AA-avartanshil-arthashastra.pdf`](References/Madhyasth-Darshan/AA-avartanshil-arthashastra.pdf) (official download, 2024 printing) and registered in References README/MANIFEST, `r2-artifacts.json` and `CLAUDE.md`; its rights are recorded there like MSM's (Git-retained active-translation source, by site-owner decision). Remaining: locate *Vyavaharvadi Samajshastra* and *Manav Vyavahar Darshan* ([plan §8](docs/prosperity-economics-study-plan.md#8-sources)). |
| REF-AA-TR | P1 | partial | Working English translation of AA in the [AA workspace](References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/README.md), following the KD method. Phase 0 is done: source pinned (SHA-256, 164 PDF pages, printed = PDF − 10), 164 page images with `Scripts/_aa_render_page_images.py --check`, README, glossary additions seeded with candidate economic terms, and review ledger. Phase 1 has the chapter-level inventory and special-layout pages. A 35-term key-term list (20 to decide, 15 to confirm), each term checked against the page images, is in the [AA glossary](References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/AA-Glossary-Additions.md#key-terms-for-review). All 35 key terms were approved on 6–7 October 2026, recorded in its Decisions table, and made project-wide in `MD-Mapping.xlsx` (see `REF-TERMS`). Translation began in page order on 7 October 2026 (the key-term review served as the terminology pilot): the whole book (PDF pp. 1–164: front matter, chapters 1–9 and the trailing pages) is translated in first pass in [`AA-Avartansheel-Arthshastra-English.md`](References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/AA-Avartansheel-Arthshastra-English.md) (chapters 3–9 on 13 October 2026, with their term choices in `AA-Translation-Term-Log.md`). Author review began on 13 October 2026: two passages on pp. 11–12 were revised, and 149 passages with unclear Hindi structure are indexed in [`AA-Unclear-Passages.md`](References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/AA-Unclear-Passages.md) for re-reading. The author's renderings of 16 October 2026 (समाज गति = social participation; समझदार परिवार = wise family) were applied to the AA text on 30 December 2026, together with the author's decision that अखण्ड समाज गति = participation in undivided society (p. 94). On 30 December 2026 the 125 body pages the economics study cites were fidelity-reviewed against the page images (nine corrections, in the ledger), and findings on eight unclear passages (U-026, U-071, U-075, U-121, U-125, U-129, U-143, U-147) were added for the author to confirm. **Next:** the author settles the indexed passages and the terms still proposed (glossary); fidelity-review the remaining 24 body pages (printed pp. 11–12, 36–40, 43, 69, 85–89, 96–100, 103, 108–109, 111, 121), the front matter and the trailing pages. The complete first pass met the drafting gate; the study's first draft now exists, and its pre-release checks against the reviewed translation are `ST-PE-01` ([plan §8–§9](docs/prosperity-economics-study-plan.md#8-sources)). |
| REF-TERMS | P2 | pending | Carry the project-wide terminology decisions of 7 October 2026 ([AA glossary](References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/AA-Glossary-Additions.md#decisions); already in `MD-Mapping.xlsx` and the KD glossary) into text that still uses the earlier renderings. KD English: the front-matter outline (PDF pp. 15–16) reuses MVD's "family-based self-governance orderliness" twice; a change needs both KD review PDFs rebuilt and their hashes updated in `r2-artifacts.json`. Studies (study-update PRs): "Production-Work" as the name of the production dimension across several studies and research notes, "evaluation of labour" and "transportation" (Axiology-Value-Theory), "labour value" (The-Ontology-of-Coexistence and companions), "self-governance orderliness" or "self-organising orderliness" (Family-Relationships-And-Values, Human-Behavior-And-Society, How-To-Form-Self-Sustaining-Organizations), and the Primer. Quotations of published MVD, SB or JV English stay as published. The five decisions of 13 October 2026 (कृत, कारित, अनुमोदित = done, caused and intended; स्वतंत्रता = independence; अस्तित्व दर्शन ज्ञान = knowledge of coexistence; संतुष्टि = contentment; सुविधा = facilities for public services), and the same day's ruling that bare अस्तित्व दर्शन = the holistic view of existence (already KD's and MD's rendering; AA changed in 17 places), are in `MD-Mapping.xlsx`, the KD glossary and the KD body (front-matter list "10. The Knowledge", pp. 30, 69, 112, 148, 149); no study uses the superseded renderings outside published quotations (SB p. 116 in Ethics-And-Morals-In-Human-Beings stays). **KD body, decisions of 16 October 2026:** KD still has "societal motion" or "the movement of society" for समाज गति on pp. 99 and 114–117, and "understanding-endowed family" on p. 116; change them to "social participation" and "wise family" after checking the page images, then rebuild the KD PDFs as for any KD body change. **Skill and proficiency:** the Primer and its book plan pair the Hindi terms the wrong way round ("skill (*kushalata*)", "proficiency (*nipunata*)"); by key term 33 and MD-Mapping rows 466–467, निपुणता (*nipunata*) = skill and कुशलता (*kushalata*) = proficiency. The Primer's English explanations are right; only the Hindi labels need swapping. |
| R2-BACKUP | P2 | partial | Independent private [Google Drive backup](docs/r2-google-drive-backup.md) of both R2 buckets completed on 26 September 2026: 3,322 objects, 12 archive parts, download SHA-256 verification and local recovery drill. Remaining: choose deletion-protection retention and confirm legitimate corrections/withdrawals still work before applying bucket locks. |
| R2-KD | P2 | partial | Keep KD, MSM and AA source PDFs and the two generated KD review PDFs in Git until that translation workflow no longer needs them. Standing exception, not a new job. |
| REF-KD-P3 | P2 | partial | Phase 3 — sentence-level bilingual review in batches of at most five printed pages. Complete source-review coverage at the saved checkpoint: printed pp. 1–29 and 135–153 (48 pages); pp. 30, 58 and 96 have only targeted passage checks. Both PDFs rebuilt and verified. **Exact next batch: printed pp. 30–34 (Hindi PDF positions 55–59)**; then pp. 35–49, 50–134, and front matter by explicit PDF position. Use the [review ledger](References/Madhyasth-Darshan/KD-Karm-Darshan-English/KD-Source-Image-Review-Ledger.md) for accepted evidence; earlier selective checks do not certify whole pages. |
| REF-KD-P4 | P2 | partial | Phase 4 — bounded primary-source investigation is recorded in the glossary and [review ledger](References/Madhyasth-Darshan/KD-Karm-Darshan-English/KD-Source-Image-Review-Ledger.md#interpretive-limits-of-the-sequential-batches). The functional mapping of कासा–आकूति–मेधा is confirmed; its English names, contextual विन्यास and the members of ता-त्रय remain provisional. Resolve those terms and the compact or ambiguous readings recorded for the priority and sequential batches through further source evidence or author-informed review. Keep provisional wording explicit; changes to approved terminology require a recorded decision. |
| REF-KD-P5 | P2 | pending | Phase 5 — after all source-review batches, complete an English-only continuous reading, recheck resulting changes against Hindi, reconcile terminology across chapters, and verify final HTML/English PDF/bilingual PDF completeness and page pairing. Keep the unpublished working-translation status until explicitly released. |
| R2-HISTORY | P3 | deferred | Git history rewrite to drop old reference blobs. Owner deferred 4 September 2026. Needs a separate freeze/re-clone window. Also covers generated-PDF Git history (`M5` in the publishing ledger). |

## Infrastructure

Cloudflare edge, site Worker, RUM, and API telemetry. How-to:
[Scripts/_cloudflare_performance.py](Scripts/_cloudflare_performance.py),
[docs/reader-analytics.md](docs/reader-analytics.md),
[docs/api-operations.md](docs/api-operations.md),
[infra/site-worker/README.md](infra/site-worker/README.md).

Live on 18 September 2026: `SITE_RELEASES_ENABLED=true`; catalog HTML carries
`X-AMD-Release`; `cfOrigin` is 0 on catalog, generated PDF, reference PDF, and
`/api/studies/health`. Zone SSL is Full (Strict). GitHub Pages is no longer the
public HTML/PDF origin. Do not reopen that cutover.

Already listed elsewhere: `UX-06` (field RUM), `R2-BACKUP` (R2 deletion
protection), and `API-SMOKE` (authenticated write smoke).

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| CF-PDF-CACHE | P2 | later | Generated study PDFs remain `must-revalidate` (live HEAD 18 Sep 2026). Catalog HTML with a revision is immutable for a year. Measure with `UX-06` before lengthening PDF cache or adding revisioned PDF URLs. |
| CF-HSTS | P3 | deferred | Optional submission of `analyticmadhyasthdarshan.org` to the HSTS preload list. The header already includes `preload`. Hard to undo. |

## Transcription

How-to:
[References/Madhyasth-Darshan/Nagraj-Recorded-Sessions/TRANSCRIPTION-PROGRAM.md](References/Madhyasth-Darshan/Nagraj-Recorded-Sessions/TRANSCRIPTION-PROGRAM.md),
[outputs/phase4-docs/PHASE-4-PILOT-STATUS.md](outputs/phase4-docs/PHASE-4-PILOT-STATUS.md).

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| TR-PILOT | P1 | pending | Human listening pass on the five-video pilot. Excel workbooks exist; 394 native segments remain UNREVIEWED. |
| TR-SERIES | P2 | pending | Transcribe the 17-part सहअस्तित्ववादी विज्ञान series (20.1 h). Not started. |
| TR-CHANNEL | P3 | pending | Full-channel transcription of the remaining ~150 h. |
| TR-SBAP | P2 | pending | Spiritual Practice and Realization was released on 27 September 2026 with this check still open: check the audio of the 2010 Amarkantak session *Sakshatkar – Bodh – Anubhav – Praman* at the segments the study cites (03:03–03:30, 04:43, 12:54, 13:09, 17:30, 21:13, 22:28, 26:50, 31:15–32:48, 34:07, 41:14). |

## Theme

How-to: [Assets/Theme/review.md](Assets/Theme/review.md).
The icon kit itself is delivered.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| THEME-DECKS | P2 | pending | Apply the shared theme to the teaching decks without altering authored evidence. Staged presentation build required. Twelve decks are registered (December 2026); the [deck review](Assets/Theme/review.md#deck-by-deck-findings) covers the eight that existed when it was written, so review the four newer ones first. |

## Studies

Catalog `ongoing` rows remain the public catalog. This table is the working
list of first drafts still to write, plus flagged study edits. Drafts that
already exist are not listed here.

The `ST-READ-*` work follows the [readability review](docs/studies-readability-review-2026-09-26.md):
preserve every study's full substantive information and improve understanding,
with no length target or removal of detail as a readability remedy. Completed
ontology reviews remain closed. Notes that readers send from study pages
(`UX-09`) are evidence for these rows: read them before choosing what to revise.
The `ST-DRAFT-*` rows follow catalog / Start here order, not proposal-number
order.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| ST-READ-01 | P1 | partial | Independent prose pilot completed in Why Humans and Axiology: six-perspective definitions, all value/faculty tables, source support and qualifications retained; caregiver explanations and content-retention review complete. Reader feedback collection is ongoing; assess the original/revised passages with those responses before claiming comprehension improvement. See the [implementation record](docs/studies-readability-review-2026-09-26.md#11-independent-implementation-on-4-october-2026). |
| ST-READ-02 | P1 | partial | Independent Ontology and Epistemology revisions completed: full exposition retained, conceptual connections and examples explained, section identifiers preserved, and affected references/companions repaired and rebuilt. Reader-dependent assessment and any resulting iteration remain deferred while feedback collection continues, as requested on 4 October 2026. See the [implementation record](docs/studies-readability-review-2026-09-26.md#11-independent-implementation-on-4-october-2026). |
| ST-READ-03 | P2 | partial | **Phase 4 (Study Readability & Comparative Fairness Rollout):** Independent readability and comparative-fairness rollout completed across *Nature of Time*, *How to Form Self-Sustaining Organizations*, *How Undivided Society Is Established*, *Spiritual Practice and Realization*, *Artificial Intelligence and Coexistence*, and *From Unit Activity to Human Orderliness: A State-Dynamic Reconstruction of Coexistence*: meaning-first openings and technical glosses added, source-as-speaker phrasing replaced with direct philosophical claims and parenthetical citations, comparative sections and normative-vs-empirical qualifications aligned, and 100% of substantive and formal content retained. Reader-dependent comprehension assessment remains deferred alongside `ST-READ-01` / `ST-READ-02`. See the [implementation record](docs/studies-readability-review-2026-09-26.md#12-phase-4-rollout-on-17-october-2026). |
| ST-PE-01 | P2 | pending | [Prosperity Economics and Right Use](Studies/Prosperity-Economics-And-Right-Use/) (first draft 13 October 2026, from the AA first pass) was released on 17 October 2026 with checks still open. The AA check is done (30 December 2026): all 500 sentences of the study and its technical note that cite AA, on 125 pages, were compared with the page images; 121 were corrected, with the deck, and the MVD page numbers, which had been entered one too low, and two SB pages were put right. Still open: add the two cyclical-economy figures proposed in the [plan](docs/prosperity-economics-study-plan.md#6-optional-formal-companion); settle the open author decisions (title, stock-flow technical note, treatment of trade and supply chains); consult *Vyavaharvadi Samajshastra* and *Manav Vyavahar Darshan* once located (`REF-AA`). |
| ST-AI-01 | P2 | pending | Have two people who know the texts classify the 122 activities for AI separately, without seeing Appendix A of the [technical note](Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-AI-And-The-122-Activities-Of-Jeevan.md) (its Appendix B.1), then settle the differences and revise the counts in §3. Both readings so far were made by AI systems; 42 entries are marked borderline. Check at the same time the 28 activities that §1.4 counts as sharing their names with deluded living (listed in its Editorial Notes), also counted by an AI system. |
| ST-AI-02 | P3 | pending | Reconcile the brain "organises bodily signals and memory" in [Artificial Intelligence and Coexistence](Studies/Artificial-Intelligence-And-Coexistence/) §1.3 with MSM p. 20, which places *shruti* and *smriti* in *jeevan* and not in the brain; consider citing JV pp. 83 and 166 on machines there. |
| ST-INV-01 | P3 | pending | In the [pair inventory](Studies/The-Epistemology-of-Coexistence/Research-Note-Activity-Pair-Inventory.md), the condensed definitions of smell and visible form (rows 31–32) are not in MVD p. 348; MSM p. 109 has wording to use. MSM p. 108 places harsh and soft speech with *mridu–kathor*, which bears on "Sound has no pair" (§8). |
| ST-DRAFT-01 | Catalog | pending | First draft: [Philosophy of Mind and Jeevan](Studies/Philosophy-Of-Mind-And-Jeevan/) (proposal #11). |
| ST-DRAFT-02 | Catalog | pending | First draft: [Chitta, the Brain, and the Architecture of Memory](Studies/Chitta-Brain-And-Memory/) (proposal #27). |
| ST-DRAFT-03 | Catalog | pending | First draft: [Methodology and Hermeneutics](Studies/Methodology-And-Hermeneutics/) (proposal #12). |
| ST-DRAFT-04 | Catalog | pending | First draft: [Education and Sanskar](Studies/Education-And-Sanskar/) (proposal #15). |
| ST-DRAFT-05 | Catalog | pending | First draft: [Governance Justice and Undivided Society](Studies/Governance-Justice-And-Undivided-Society/) (proposal #16). |
| ST-DRAFT-07 | Catalog | pending | First draft: [Nature Ecology and Right Use](Studies/Nature-Ecology-And-Right-Use/) (proposal #18). |
| ST-DRAFT-09 | Catalog | pending | First draft: [Death Continuity and Rebirth](Studies/Death-Continuity-And-Rebirth/) (proposal #21). |
| ST-DRAFT-10 | Catalog | pending | First draft: [Language Meaning and Definition](Studies/Language-Meaning-And-Definition/) (proposal #22). |
| ST-DRAFT-11 | Catalog | pending | First draft: [Work Action and Karma](Studies/Work-Action-And-Karma/) (proposal #23). |
| ST-DRAFT-12 | Catalog | pending | First draft: [Free Will Choice and Agency](Studies/Free-Will-Choice-And-Agency/) (proposal #24). |
| ST-DRAFT-13 | Catalog | pending | First draft: [Health Body and Restraint](Studies/Health-Body-And-Restraint/) (proposal #25). |
| ST-DRAFT-14 | Catalog | pending | First draft: [God Divinity and the Sacred](Studies/God-Divinity-And-The-Sacred/) (proposal #26). |

## Extensions

Projects that extend the collection beyond the site's catalog studies.

| ID | Pri | Status | Remaining need |
| --- | --- | --- | --- |
| BOOK-01 | P2 | partial | The complete first manuscript draft of *The Human Possibility* is in [Markdown](Primer/madhyasth-darshan-primer.md), with a locally generated PDF ([build instructions](Primer/README.md#build-both-pdfs)), following the approved [book plan](Primer/madhyasth-darshan-primer-book-plan.md): six parts, twenty chapters, four explanatory figures, glossary, chapter source notes, opening portrait/wish and final Hindi song. Selected primary passages, conceptual coverage, narrative continuity and rendered layout have been checked. Following reader approval of the Chapter 1 revision, Chapters 2–20 now use the same teaching approach: a brief recognisable situation, an early philosophical proposal, connected explanation of its concepts, and a return to their fulfilment in living. On 17 October 2026, all twenty chapter examples (`E01`–`E20`) were reviewed and revised to eliminate repeated domestic motifs and repetitive paragraph-level caveats, and primary-source insights from *Avartansheel Arthshastra* (`AA`) and *Karm Darshan* (`KD`) (*avartansheelta*, the five domains of *sadviniyog*, the fourfold split of material wealth, *gram sarvekshan*, need-based family sharing paired with *shram mulya* exchange via the *vinimay kosh*, the three-stage transition from wholesale prices to labour value, and the `KD` p. 139 rule on instruments/*yantra*) were integrated across the book plan, Chapters 1, 5, 15, 17, and 18, the glossary, and the chapter notes. Next, test Chapters 3, 8, 17 and 19 with intended readers for comprehension, concept relationships and the limits of examples; use that feedback for revision, then complete the whole-manuscript publication source audit, copyedit and final proof. The book remains in `Primer/` outside the study catalog; the separate Ethics-study correction (ST-FIX-02) was completed on 4 October 2026. |
| BOOK-02 | P2 | partial | The first complete draft of [*A Formalization of Madhyasth Darshan*](Formalization/A-Formalization-Of-Madhyasth-Darshan.md) is written: thirty-eight chapters that set the darshan down as a network of changes over a constant ground, with proofs and program checks. Next, have someone who knows the Hindi texts go through the model, its lists of changes and the [questions for the texts](Formalization/A-Formalization-Of-Madhyasth-Darshan.md#37-thirty-seven-questions-for-the-texts). The later steps, and their order, are in [chapter 7](Formalization/A-Formalization-Of-Madhyasth-Darshan.md#7-what-comes-later). The book is in `Formalization/`, outside the study catalog. |

## What does not belong here

- Skill, PR, and CI **process checklists** (how to finish one change).
- Scholarly **Open problems** inside a study (published research questions).
- Catalog **Draft** studies that already have a document (they are in progress).
- Session-only agent TodoWrite lists.

## Done in the same registers (do not reopen)

- References `R2-RIGHTS` (30 December 2026): the fourteen third-party PDFs without a recorded right to redistribute are settled. Nine are linked instead of stored, four that no study cites are removed, and Vivekananda's *Practical Vedanta* is replaced by a clean copy of the public-domain text. Quotes from linked works are checked against the exact copy we quoted, and a monthly run reports a linked source that has changed or gone ([AGENTS.md](AGENTS.md) §6).
- References `REF-TEXTS` (30 December 2026): the full texts of eight web articles that we may only link to (six Stanford Encyclopedia entries, Poorvam on *rasa*, Carroll 2010) are removed. Each has a dated edition or Web Archive copy on record, so the quotes stay checkable. Old versions remain in Git history (`R2-HISTORY`).
- Infrastructure `CF-PDF-206` (30 December 2026): a request for a whole PDF, or for a page of an earlier release, now gets `200` instead of `206`. The wrong status also stopped "Save offline" in tabs left open across a release. A resumed download whose file has been replaced now gets the whole new file.
- Website `UX-10` (30 December 2026): the contributor portal keeps text typed while a draft is being saved, just before the form changes to another draft. It stays with the draft it was typed in. A button that opens another draft locks both forms until that draft is loaded; a change of study or file type does not, so that Tab still reaches the next field.
- Website `UX-09` (29 December 2026): reader improvements from the site review. Passage search puts the most relevant study first, shows three passages from each and accepts British and American spellings, as does the title search on the home page. The home page shows reading times and offers "Continue reading" for the place left last in this browser. Slide buttons have plain names, and each study page lists its companion notes. A glossary page shows the shared definitions, finds a word in Hindi or English and links to the passages that use it. Each of the five core studies has a five-minute version. On a phone the home page is half as long: long parts fold behind buttons. A missing address shows a page that suggests the study it resembles, also under a former name. Study pages ask "Was anything unclear?" and take a private note without sign-in; moderators read the notes, grouped by passage, on any discussion page ([how it works](infra/discussions-worker/README.md#notes-about-unclear-passages)). The glossary and five-minute versions are in `sitemap.xml`.

- Studies `ST-DRAFT-08` (22 December 2026): first draft of [Science Technology and Human Purpose](Studies/Science-Technology-And-Human-Purpose/) added and registered as Draft ([PR #590](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/590)).

- Studies `ST-READ-03` Phase 4 Rollout (17 October 2026): extended meaning-first openings, technical-term glosses, direct philosophical exposition without source-as-speaker phrasing, and comparative fairness across [Nature of Time](Studies/Nature-Of-Time/), [How to Form Self-Sustaining Organizations](Studies/How-To-Form-Self-Sustaining-Organizations/), [How Undivided Society Is Established](Studies/How-Undivided-Society-Is-Established/), [Spiritual Practice and Realization](Studies/Spiritual-Practice-And-Realization/), [Artificial Intelligence and Coexistence](Studies/Artificial-Intelligence-And-Coexistence/), and [From Unit Activity to Human Orderliness: A State-Dynamic Reconstruction of Coexistence](Studies/A-State-Dynamic-Model-Of-Coexistence/), preserving 100% of substantive and formal content and rebuilding all affected readers and catalogs. Reader-exercise evaluation remains tracked in `ST-READ-01`–`ST-READ-03`.

- Website `UX-07` Phase 3 (15 October 2026): expanded `Studies/glossary.json` from 32 to 53 terms with 21 core realisation, evaluation, value, and prosperity definitions and synced inline tooltips across all 38 tracked study/companion reader HTML files; added reading-time cues (`~N min read`), a persistent 5-stage `.reader-path-context` banner in `.reader-opening`, and stage/next-stage progression links in `.reader-ending` in `Assets/reader/reader.js` and `Assets/reader/study-tools.css`; and aligned `Studies/start-here.json` with all 28 studies in `#start-here`.

- Website `UX-08` Phases 1 & 2 (15 October 2026): aligned `Studies/index.html`, `Studies/README.md`, and `Studies/proposal-registry.json` across all 28 studies; added the 5 missing studies (`Artificial-Intelligence-And-Coexistence`, `Spiritual-Practice-And-Realization`, `Prosperity-Economics-And-Right-Use`, `Governance-Justice-And-Undivided-Society`, `Health-Body-And-Restraint`) to `#start-here`; fixed `Family-Relationships-And-Values` direct reader link, `"sepia"` theme migration, and initial `#start-here` scroll-spy state; and deepened the 5-stage inquiry and `#approach` orientation around *adhyayan* → *anubhav* and *samriddhi* (prosperity without accumulation). Reader-exercise verification remains in `UX-08`.

- Studies `ST-DRAFT-15` (14 October 2026): [Artificial Intelligence and Coexistence](Studies/Artificial-Intelligence-And-Coexistence/) restored as a Draft (PR #555), expanded in first-draft PR #556, and released; the [personal AI assistant technical note](Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-The-Personal-AI-Assistant.md) moved beside it with only its parent pointer changed, following the [proposal review](docs/ai-assistant-proposal-review-2026-10-04.md), and its 31-slide companion deck is registered as `personal-ai-assistant`.

- Studies `ST-FIX-01`, `ST-FIX-02`, and `ST-ILL-01` (4 October 2026): updated Epistemology's Spiritual Practice link/scope and verified Activity Anatomy Pass One §5 MVD locators against printed pp. 339–348 (`ST-FIX-01`); corrected Ethics §3.2 to whole-group guidance of *priya–hita–labha* by *nyaya–dharma–satya* and aligned criticism, Editorial Notes, and bibliography (`ST-FIX-02`); added the shared-water neighbourhood/group-boundary illustration to Undivided Society §3.2 (`ST-ILL-01`); rebuilt affected outputs.

- Studies `ST-DECK-01` (14 October 2026): removed the 18 SOURCE ACCOUNT badges from the Personal AI Assistant deck, as in the Prosperity Economics deck; untagged content now presents the primary texts. The slide 3 legend and the slide 1 and 3 notes were updated to match; THIS NOTE'S PROPOSAL and RESEARCH badges remain.

- Studies `ST-DRAFT-06` (13 October 2026): first draft of [Prosperity Economics and Right Use](Studies/Prosperity-Economics-And-Right-Use/) written from the complete AA first pass, with JV, MVD and KD, comparative economics, Indian and Advaita sources and the sciences of satiation, and a section on measurement and AI in the cyclical economy; registered as Draft. Pre-release work is `ST-PE-01`.

- References `REF-KD-P2` (4 October 2026): revised and independently rechecked printed pp. 135–138 and 146 against Hindi images, with a targeted p. 30 correction; rebuilt the English and bilingual PDFs (182/364 pages), checked all English-page pairings and layout, and updated the two retained output hashes. Detailed evidence and interpretive limits are in the [KD review ledger](References/Madhyasth-Darshan/KD-Karm-Darshan-English/KD-Source-Image-Review-Ledger.md).

- References `REF-KD-P1` and `REF-KD-LEDGER` (4 October 2026): rebuilt the KD glossary workbook with the August 31 decisions, preserving base mapping values; reconciled the historical passage checks on pp. 30, 35–37 and 42 including the p. 37 relative-clause scope; replaced the obsolete plan reference; recorded the review/resumption method. Evidence is in the [KD review ledger](References/Madhyasth-Darshan/KD-Karm-Darshan-English/KD-Source-Image-Review-Ledger.md). Continued translation work remains in `REF-KD-P3`–`REF-KD-P5`.

- Book `BOOK-01` planning and source analysis: approved concept/chapter map, connected groups, three-eshana comparison and example catalogue, with guiding questions and cumulative scene development aligned to *The Human Possibility*, and the final drafting comments incorporated after source checks for terminology, relationships, prosperity and continuity; natural acceptance, health/restraint, sanskar/continuity, ten council levels and evaluative-triad mapping resolved in the [plan's source decisions](Primer/madhyasth-darshan-primer-book-plan.md#verified-decisions-for-chapter-sources) on 2 October 2026. Manuscript and production work remain in BOOK-01; applying the finding to the separate Ethics study is ST-FIX-02.

- Website `DIS-01`: opt-in direct-reply mail, durable retries, safe unsubscribe and private reporting/moderation implemented in [PR #534](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/534). SQLite and Chromium/WebKit checks pass; the owner confirmed the authorized test email arrived in Spam on 27 September 2026, and local unsubscribe passed. Inbox placement is not established. Publication follows PR merge.

- `CI-D1-DEPLOY`: owner corrected the migration token's D1 Edit permission; [deployment retry](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/actions/runs/36290075273) succeeded for both Workers, applied `0003_magic_return.sql`, and passed active-version, confirmation-page and 13 production read-only checks (27 September 2026). Workflow diagnostics and credential isolation are in [PR #533](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/533).

- CI `R1`–`R8` and `PPTX-DIAG-01`: completed through [PR #517](https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/517) and its tested lifecycle repairs, with all five public phases, older-dashboard Live navigation, six retained-history reads, 11 isolated deployed offline/recovery checks, same-zone canaries, strict PDF repeat renders, font contracts, summaries, retention policy and trusted recovery verified; fixture #518 retired and closed (27 September 2026). See [.github/CI-IMPLEMENTATION.md](.github/CI-IMPLEMENTATION.md#public-lifecycle-acceptance-26-27-september).

- `ST-ONT-02`: implemented the [Section 1 teaching-order and Editorial Notes review](docs/ontology-review-2026-09-20.md), including source-qualified prose changes, consolidated notes, section-reference repairs across related studies, substantive harmonisation of both teaching decks and the presenter's scripts, and rebuilt artifacts (20 September 2026).

- `ST-ONT-01`: implemented the [ontology review](docs/ontology-review-2026-09-19.md), including primary-text corrections, comparative coverage, cross-study terminology, prose, companions and teaching decks (19 September 2026).

- Website phases 1–5 (PRs #396–#403) and nav/listen fixes #404–#409.
- Public API phases 1–3.
- GPU transcription pipeline (VAD-off, Vulkan).
- Revisions 2 and 3 of the five Start here transcripts (18 and 26 September
  2026). Revision 3 reconciles the current studies and strengthens conceptual
  coverage, comparisons, and spoken introductions. Wording acceptance and timed
  delivery remain in `AUD-01`.
- Shared icon/illustration kit in `Assets/Theme/`. Site surfaces (landing
  nav, social cards, portal wait/toggle) shipped as `THEME-SITE`. Deck
  rollout remains `THEME-DECKS`.
- Public site cutover to `amd-site` (`SITE_RELEASES_ENABLED=true`). HTML and
  generated/reference PDFs are Worker-served; do not reopen GitHub Pages hosting.
- Website `SITE-01`, `SITE-02`, `UX-01`–`UX-03`, `OPS-01` (PR #493).
- Shared `amd-theme` toggle, dual-search hint, reader progress/offline, mobile
  glossary sheet, Start here chips, and portal `<div class="back-link">` UX
  repairs.
- Infrastructure `CF-SLO`, `CF-ANALYTICS`, `CF-SSL`, and `CF-BOTS` (18 September
  2026). Remaining: `CF-PDF-CACHE` (after `UX-06`) and deferred `CF-HSTS`.
