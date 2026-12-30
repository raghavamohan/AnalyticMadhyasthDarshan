# MD-Mapping Sources — Extracted Hindi–English Pairs

Phase 1 extraction artifacts supporting an update to `../MD-Mapping.xlsx` from Rakesh Gupta's
published/working translations (JV, MVD, SB), so KD-Karm-Darshan-English stays consistent with
his established terminology.

## Files

- `extract_pairs.py` — extraction script. Walks PDF text blocks per page, classifies each as
  Hindi (`hi`), English (`en`), or `mixed`, merges consecutive same-class blocks into paragraph/item
  units, and pairs each Hindi unit with the English unit that immediately follows it.
- `mvd_pairs.json` — 597 pairs from `MVD-Madhyasth-Darshan-Coexistentialism.pdf` (item/bullet granularity).
- `sb_pairs.json` — 147 pairs from `SB-Samadhanatmak-Bhautikvad.pdf` (paragraph granularity).
- `build_candidates.py` — Phase 4: uncovered tokens at freq ≥ 2 vs live `MD-Mapping.xlsx`.
- `gather_new_term_evidence.py` — evidence packs for candidate tokens.
- `phase4_apply_rows.py` / `phase4_new_rows.json` — apply curated Phase 4 rows.
- `kd_missing35_rows.json` — 35 KD-Glossary-Additions lemmas formerly missing from MD-Mapping (rows 2208–2242).
- `kd_verify_against_mapping.py` — KD glossary/body vs MD-Mapping report.
- `phase4_review_cards.*` — remaining technical candidates for continued curation.

Each pair entry: `{book, hi, en, hi_page, en_page}` — page numbers are PDF page numbers (1-indexed), not printed page numbers.

## Known limitations

- **JV excluded.** `JV-Jeevan-Vidya-An-Introduction.pdf` is English-only in this copy (no
  Devanagari text layer despite the translator's note describing a bilingual edition). It's
  useful for cross-checking Rakesh Gupta's English phrasing/transliteration conventions, but
  contributes no Hindi→English term pairs.
- **SB has no English past ~printed p.272.** Pages ~273–298 (closing chapters, e.g. "9)
  संकरीकरण और परंपरा") are Hindi-only in this file — confirmed by reading the raw page text, not
  an extraction artifact. `sb_pairs.json` has 10 entries with `en: null` marking this tail.
- **MVD has occasional block-order noise** on pages with non-standard sub-layout (e.g. item 7
  "प्रमाण/The Evidence" merges oddly because that page's Hindi/English blocks aren't laid out in
  the usual stacked order). A handful of pairs like this exist; most are clean.
- Page-level merging only — a block that straddles pages is joined to its continuation, but the
  hi→en pairing itself is positional, not semantic. Some pairs will be noisy; Phase 2 (semantic
  alignment against MD-Mapping.xlsx) needs to tolerate this rather than assume 1:1 clean alignment.

## Phase 2 — done (2026-07-08)

See [`PHASE2-CHANGELOG.md`](PHASE2-CHANGELOG.md) for the full writeup. Summary: 927 of ~1536
glossary rows had MVD/SB evidence; 695 confirmed (citation added only), 59 updated in place
(English term changed per the MVD > SB > existing priority rule — old value preserved in a
column F note), 173 flagged as ambiguous (evidence found but term-level rendering unclear —
left untouched). One special case — परावर्तन/प्रत्यावर्तन — was left as-is but flagged for a
manual decision since it contradicts an explicit KD-specific ruling on record.

## Phase 3 — done (2026-07-08)

See [`PHASE3-CHANGELOG.md`](PHASE3-CHANGELOG.md). Summary: checked all 4 translated KD chapters
against the Phase 2 conflict list (no body-text changes needed — the two terms that actually
appear, ताप and वास्तविकता, are correctly kept as contextual exceptions rather than updated to
the new global value; two stale documentation citations were fixed instead). Added 53 new
`MD-Mapping.xlsx` rows (2095–2147) for terms frequent in MVD/SB but previously missing from the
glossary entirely, including स्वभावगति, सहअस्तित्ववाद, and the six paired dṛṣṭi terms.

## Phase 4 — done (2026-07-10)

See [`PHASE4-CHANGELOG.md`](PHASE4-CHANGELOG.md). Summary: regenerated MVD/SB pairs; built **818**
freq≥2 uncovered candidates with evidence; applied **60** curated high-confidence rows
(2148–2207) after automated proposers proved too noisy on paragraph-aligned pairs; left **293**
technical review cards for continued curation. KD verification report:
[`KD-vs-MD-Mapping-report.md`](KD-vs-MD-Mapping-report.md).

```powershell
python build_candidates.py
python gather_new_term_evidence.py candidates_freq2.json mvd_pairs.json sb_pairs.json phase4_evidence.json
python phase4_apply_rows.py
python kd_verify_against_mapping.py
```

## AA glossary alignment — done (2026-10-07)

Raghava made the *Avartansheel Arthshastra* (AA) terminology decisions project-wide.
The decisions and their reasoning are in
[`../AA-Avartansheel-Arthshastra-English/AA-Glossary-Additions.md`](../AA-Avartansheel-Arthshastra-English/AA-Glossary-Additions.md).
`MD-Mapping.xlsx` changed in three ways; each changed row keeps its previous value
in the notes column (F):

- **Twelve rows updated:** श्रम मूल्य (76), तृप्ति बिंदु (314), दूर दर्शन, दूर गमन, दूर श्रवण
  (669–671), उत्पादन-कार्य (905), परिवार मूलक स्वराज्य व्यवस्था (1322), शोषण (163, 793),
  प्रयोजनीयता, प्रयोजनशीलता (322), कोष (719) and मुद्रा (1427).
- **Spelling variants** added to four Hindi keys: दूरश्रवण, दूरदर्शन, दूरगमन and
  व्यवसाय में स्वावलंबी.
- **60 rows appended (2246–2305)**, marked "AA glossary addition", for AA terms the
  workbook lacked.

`../KD-Karm-Darshan-English/KD-Translation-Glossary.xlsx` was rebuilt with
`python Scripts/_kd_build_glossary_xlsx.py`.

## Author decisions of 13 October 2026 — done

Raghava made five more terminology decisions project-wide while reviewing the AA
translation (recorded in the AA glossary's proposed table, now `approved`):

- **कृत, कारित, अनुमोदित = done, caused, intended**, the author's KD rendering. Rows
  1337–1339 changed from doing / getting done / consenting, with the old values kept
  in the notes column (F).
- **स्वतंत्रता = independence**, confirmed in the notes of rows 238 and 1061 (कर्म
  स्वतंत्रता stays "freedom of action").
- **सुविधा = facilities** where it means public or village services; noted in row 870.
- **Four rows appended (2306–2309):** अस्तित्व दर्शन ज्ञान = knowledge of coexistence,
  कृत, कारित, अनुमोदित = done, caused, intended, संतुष्टि = contentment (shared with
  संतोष), and सुविधा (public services) = facilities.
- **Bare अस्तित्व दर्शन = holistic view of existence** (without ज्ञान), the rendering
  KD and row 566 already use; row 2310 appended, and the note on row 2306 now points
  to it. AA's earlier "the darshan of existence" was replaced in all 17 places.

The KD glossary records the same decisions, `KD-Translation-Glossary.xlsx` was
rebuilt, and the KD body was updated where the source images confirm the Hindi.

## Author decisions of 16 October 2026 — done

Raghava settled two more renderings project-wide while reviewing *Prosperity Economics
and Right Use*:

- **समाज गति = social participation**, aligning with Rakesh Gupta's *Jeevan Vidya* p. 154
  rendering ("nourishment and protection of our body and social participation") and
  replacing "the motion of society", "societal motion", and "societal participation".
  Row 650 in `MD-Mapping.xlsx` updated (old value kept in column F).
- **समझदार परिवार = wise family**, replacing "understanding family" and
  "understanding-endowed family" (KD p. 115; AA pp. 14, 27, 120). Row 2311 appended to
  `MD-Mapping.xlsx`.
- The AA text follows both from 30 December 2026. The AA page lists in rows 650 and
  2311 were corrected then (p. 72 has no समाज गति; p. 75 and p. 14 were missing).
- **अखण्ड समाज गति = participation in undivided society** (author decision, 30 December
  2026; AA p. 94, formerly "the motion of undivided society"). Row 2312 appended.

