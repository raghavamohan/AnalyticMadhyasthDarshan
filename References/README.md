# References

Reference catalog for sources cited across `Studies/`. Approved large payloads are
served at their stable `/References/...` URLs from Cloudflare R2; the three active
translation sources remain in Git. See
[MANIFEST.md](MANIFEST.md) for the citation audit,
[r2-artifacts.json](r2-artifacts.json) for the storage/checksum source of truth, and
[NOT-DOWNLOADED.md](NOT-DOWNLOADED.md) for works linked externally only.

**What remains in Git**

- Small, reviewable Markdown, metadata, manifests, mappings, and translation workspaces.
- The KD, MSM and AA Hindi source PDFs while those translations are active.
- The Markdown source of the two public-domain works that we typeset ourselves (McTaggart and
  Vivekananda).

**What is stored outside Git**

- Twenty-six approved PDFs are served from the private `amd-reference-archive` R2 bucket
  through the allowlisted `amd-generated-pdfs` Worker.
- Nine original webpage snapshots are retained under the non-public
  `archive/original-html/` prefix.
- Eight web articles (six Stanford Encyclopedia entries, Poorvam, Carroll 2010) are linked
  only. `r2-artifacts.json` records a dated edition or Web Archive copy that does not change.
- Nine modern papers that we may not pass on are linked only. For the seven of them whose
  full text is free to read online, `r2-artifacts.json` records the address and SHA-256 of
  the copy that our quotes and page numbers follow.

**What we do not mirror**

Commercial science books, **ATR**, and other restricted material are **not** copied here. Link to the original publisher or author URL instead — see [NOT-DOWNLOADED.md](NOT-DOWNLOADED.md). **Contributors: do not upload restricted material** to this folder; only add files you may redistribute.

Run `python Scripts/_hydrate_references.py --all-public` to populate the ignored,
hash-verified cache without Cloudflare credentials. Run `Scripts/_quote_tool.py verify`
to check blockquotes; it fetches a linked work's recorded copy into the same cache and
lists every quote that it could not check. `Scripts/_check_linked_sources.py`, which also
runs monthly, reports linked works that have changed or gone. The rules are in
[AGENTS.md](../AGENTS.md) §6, "Quoting a work that we only link to".

## Directory layout

```
References/
├── README.md
├── MANIFEST.md                 Citation audit: Studies tags → files or external
├── NOT-DOWNLOADED.md           External works with original URLs
├── r2-artifacts.json           Storage, provenance, rights, size, and SHA-256 manifest
├── Madhyasth-Darshan/          Markdown/mappings, active translation sources, workspaces
├── Advaita-Vedanta/            R2 links for approved source PDFs
├── Comparative-Philosophy/     Cleaned Markdown and R2 links
├── Science/                    R2 links
├── Modern-Philosophy/          Cleaned Markdown and R2 links
└── Applied-Studies/            R2 links for openly licensed formal studies
```

To hydrate R2-published references into the ignored local cache:

```powershell
python Scripts/_hydrate_references.py --all-public
```

Audit Studies bibliographies first: `python Scripts/_audit_references.py`. Agent skill:
[.agents/skills/download-references](../.agents/skills/download-references/SKILL.md).

## Studies coverage

<!-- studies-catalog -->
| Paper | Primary tags |
|-------|----------------|
| [Aesthetics.pdf](../Studies/Aesthetics/Aesthetics.pdf) | MVD, JV, SB; Advaita (TU, BU, BG, VC); modern aesthetics (SEP Concept of the Aesthetic, SEP Kant Aesthetics, SEP Definition of Art, SEP Environmental Aesthetics, SEP Aesthetics of the Everyday external); Indian aesthetics (Poorvam Rasa external; Keating 2008, Mind and Creativity Rasa external) |
| [Ethics-And-Morals-In-Human-Beings.pdf](../Studies/Ethics-And-Morals-In-Human-Beings/Ethics-And-Morals-In-Human-Beings.pdf) | MVD, SB, JV; traditional religious ethics (SEP Theological Voluntarism, SEP Natural Law Ethics external; Matthew 22, Quran 16 external); Advaita (BG, VC); modern moral science/philosophy (Crockett 2013 R2, SEP Moral Psychology external; Curry et al. 2019, Graham et al. 2013, Greene et al. 2001, Haidt 2001, Tomasello and Vaish 2013 external) |
| [How-To-Form-Self-Sustaining-Organizations.pdf](../Studies/How-To-Form-Self-Sustaining-Organizations/How-To-Form-Self-Sustaining-Organizations.pdf) | MVD, SB, JV; AV, SV; ATR (external) |
| [Human-Behavior-And-Society.pdf](../Studies/Human-Behavior-And-Society/Human-Behavior-And-Society.pdf) | MVD, SB, JV |
| [The-Epistemology-of-Coexistence.pdf](../Studies/The-Epistemology-of-Coexistence/The-Epistemology-of-Coexistence.pdf) | MVD, SB, JV, KD; YAT (external); Advaita (BG, BU, BSB, CU, DDV, MU, TU, VC in R2; VP external); modern science/philosophy (27 works, 3 local / 24 external) |
| [Nature-Of-Time.pdf](../Studies/Nature-Of-Time/Nature-Of-Time.pdf) | MVD, SB, JVD; Advaita (MU, BG, VC); Carroll 2010, Ashtekar-Singh 2011, McTaggart 1908; external (Rovelli 2018) |
| [The-Ontology-of-Coexistence.pdf](../Studies/The-Ontology-of-Coexistence/The-Ontology-of-Coexistence.pdf) | MVD, SB, JV, AVD, KD; MAD, PS, YAT (external); Advaita (CU, TU, MU, BG, VC, DDV, BSB/BS); primary comparisons (Aquinas, Spinoza, Leibniz, Whitehead, Russell, Mach, Berkeley, Samkhya Karika); modern philosophy and science, including personal identity, cosmology, conservation, entropy, and consciousness research. The complete tag list is in [MANIFEST.md](MANIFEST.md); added external works and corrected primary-text locations are in [the ontology comparison inventory](NOT-DOWNLOADED.md#ontology-comparison--external-only). |
| [Why-Humans-Are-Not-Just-Material.pdf](../Studies/Why-Humans-Are-Not-Just-Material/Why-Humans-Are-Not-Just-Material.pdf) | MVD, SB, JV; Advaita (BU, TU, MU, CU, KU, BG, BSB, VC, DDV); classical, religious, scientific, and modern philosophy comparisons (40 entries: 1 existing reference archive, 39 external; hylomorphism, dualism, Indian pluralisms, Buddhist non-self, enactivism, emergence, normative agency, neural intervention, covert consciousness, sleep, infant and animal research, and shared-resource governance; [external sources](NOT-DOWNLOADED.md#human-sentience-and-consciousness--external-only)) |
| [How-Undivided-Society-Is-Established.pdf](../Studies/How-Undivided-Society-Is-Established/How-Undivided-Society-Is-Established.pdf) | MVD, SB, JV, JVD, AVD |
| [Axiology-Value-Theory.pdf](../Studies/Axiology-Value-Theory/Axiology-Value-Theory.pdf) | MVD, SB, JV, AVD, KD; MAD and PS (external); Advaita (BU, TU, BG, BSB, VC); Western value theory and scientific valuation research, including Killingsworth 2021 and Killingsworth, Kahneman, and Mellers 2023 (external) |
| [Family-Relationships-And-Values.pdf](../Studies/Family-Relationships-And-Values/Family-Relationships-And-Values.pdf) | MVD, JV, SB, KD |
| [Spiritual-Practice-And-Realization.pdf](../Studies/Spiritual-Practice-And-Realization/Spiritual-Practice-And-Realization.pdf) | MVD, JV, KD, AVD, SB; Advaita (BSB, BU, CU, MU with Gaudapada Karika, BG, VC); RG (Rakesh Gupta's supplied interpretation, reproduced in the study's Editorial Notes) |
| [A-State-Dynamic-Model-Of-Coexistence.pdf](../Studies/A-State-Dynamic-Model-Of-Coexistence/A-State-Dynamic-Model-Of-Coexistence.pdf) | MVD, SB, JV, AVD, KD, MSM, JVD; MAD and PS |
| [Artificial-Intelligence-And-Coexistence.pdf](../Studies/Artificial-Intelligence-And-Coexistence/Artificial-Intelligence-And-Coexistence.pdf) | MVD, SB, JV, KD; Advaita (DDV, VC, BSB); computing, philosophy of mind, and AI research (Turing 1950, Searle 1980, Amodei et al. 2016, Bender et al. 2021, Butlin et al. 2023, Driess et al. 2023, Sharma et al. 2023/2025, NIST 2024; [external sources](NOT-DOWNLOADED.md#ai-assistant-research--external-only)) |
| [Prosperity-Economics-And-Right-Use.pdf](../Studies/Prosperity-Economics-And-Right-Use/Prosperity-Economics-And-Right-Use.pdf) | AA (working translation), MVD, JV, SB, KD, JVD, AVD; Advaita (BG, BU); economics, needs, and earth-system sources (Aristotle *Politics*, SEP-AP, Mill *Principles*, Marx *Capital*, Robbins 1932, SEP-PE, Keynes 1930, Veblen 1899, Hirsch 1976, BoE 2014, Gesell *Natural Economic Order*, Georgescu-Roegen 1971, Daly 1974, Raworth 2017, Jackson 2017, Richardson et al. 2023, Kumarappa 1945, Schumacher 1973, Max-Neef et al. 1989, Doyal and Gough 1991, Hayek 1945, Ostrom 2010, Leontief 1936, Cockshott and Cottrell 1993, Cottrell and Cockshott 1993, Manu 2.94; Morton et al. 2006, Berridge and Robinson 2016, Lowe and Butryn 2007, Diener et al. 2006, Easterlin 1974, Kahneman and Deaton 2010, Killingsworth 2021, Killingsworth, Kahneman, and Mellers 2023; [external sources](NOT-DOWNLOADED.md#economics-needs-and-satiation--external-only)) |
| [Science-Technology-And-Human-Purpose.pdf](../Studies/Science-Technology-And-Human-Purpose/Science-Technology-And-Human-Purpose.pdf) | MVD, JV, SB; Advaita (KU, TU, BU); physics, philosophy, and well-being research (Chalmers 1995, Feynman et al. 1964, Friston 2010, Nagel 1974, England 2015, Hume 1739, Weber 1917, Weinberg 1977, Wittgenstein 1922, Dennett 1984, Carroll 2016, Harris 2010, Easterlin 1974, Kahneman and Deaton 2010, Killingsworth, Kahneman, and Mellers 2023, Kasser and Ryan 1996, Ryan and Deci 2000, Waldinger and Schulz 2023) |
<!-- /studies-catalog -->

## Madhyasth-Darshan/

For **MVD**, **SB**, and **JV**, Studies bibliographies and quote verification must link the **PDF**. The companion `.md` files are machine extracts of the PDF text layer for search and analysis only — do not edit them by hand, and do not cite or link them from Studies.

| Tag | File | Notes |
|-----|------|-------|
| **MVD** | [MVD-Madhyasth-Darshan-Coexistentialism.pdf](https://analyticmadhyasthdarshan.org/References/Madhyasth-Darshan/MVD-Madhyasth-Darshan-Coexistentialism.pdf) · [`.md`](Madhyasth-Darshan/MVD-Madhyasth-Darshan-Coexistentialism.md) | *Madhyasth Darshan — Co-existentialism*; English translation by Rakesh Gupta. Cite the PDF in Studies; `.md` is analysis-only (do not edit by hand). |
| **SB** | [SB-Samadhanatmak-Bhautikvad.pdf](https://analyticmadhyasthdarshan.org/References/Madhyasth-Darshan/SB-Samadhanatmak-Bhautikvad.pdf) · [`.md`](Madhyasth-Darshan/SB-Samadhanatmak-Bhautikvad.md) | *Samadhanatmak Bhautikvad*; English translation by Rakesh Gupta; [bilingual Hindi and English playlist on YouTube](https://www.youtube.com/playlist?list=PL69PCoz1OQW0dhshZ0Xv3KtZ7ajJOIpgv). Cite the PDF in Studies; `.md` is analysis-only (do not edit by hand). |
| **JV** | [JV-Jeevan-Vidya-An-Introduction.pdf](https://analyticmadhyasthdarshan.org/References/Madhyasth-Darshan/JV-Jeevan-Vidya-An-Introduction.pdf) · [`.md`](Madhyasth-Darshan/JV-Jeevan-Vidya-An-Introduction.md) | *Jeevan Vidya: An Introduction*; English translation by Rakesh Gupta. Cite the PDF in Studies; `.md` is analysis-only (do not edit by hand). |
| **MAD** | [Manav Abhyas Darshan — Hindi reader](https://db.madhyasth.org/books/read/144/) | External primary text; cited by displayed page in the 222-page native reader. No local mirror; see [NOT-DOWNLOADED.md](NOT-DOWNLOADED.md). |
| **PS** | [Paribhasha Samhita — official publications](https://originals.madhyasth.org/granth/published) · [source collection](https://u.pcloud.link/publink/show?code=kZ6Gm05ZfUbbDBW8fKmKB9ejvrO6cSRnRRH7) | External Hindi primary text; third edition 2012, printed 14 January 2016. File `15_paribhasha_sanhita_2015_ocr.pdf`, 234 pages; printed page + 8 = PDF position. No repository mirror; see [NOT-DOWNLOADED.md](NOT-DOWNLOADED.md). |
| **YAT** | [Yatharthata, Vastavikta, Satyata](https://originals.madhyasth.org/avdharna/yatharth) | Official Hindi excerpt compilation attributed on the page to *Paribhasha Sanhita* and other writings; cited by heading in The-Epistemology-of-Coexistence and The-Ontology-of-Coexistence. External webpage, with no local mirror; see [NOT-DOWNLOADED.md](NOT-DOWNLOADED.md). |
| **AVD** | [AVD-Adhyatmvad.docx.pdf](https://analyticmadhyasthdarshan.org/References/Madhyasth-Darshan/AVD-Adhyatmvad.docx.pdf) | *Realisation Centred Spiritualism* (Adhyatmvad); English WIP translation by Sanjeev Chopra |
| **JVD** | [JVD-Janvad.pdf](https://analyticmadhyasthdarshan.org/References/Madhyasth-Darshan/JVD-Janvad.pdf) | *Behaviour Centred Public Discourse* (Janvad); English WIP translation by Sanjeev Chopra |
| **MD** | [MD-Mapping.xlsx](Madhyasth-Darshan/MD-Mapping.xlsx) | Hindi–English terminology glossary (chapter/page mapping heritage); exhaustively refreshed from MVD/SB pairs in Phase 4 (freq ≥ 2 candidates; see [`MD-Mapping-Sources/`](Madhyasth-Darshan/MD-Mapping-Sources/README.md)) |
| **KD** | [KD-karm darshan v5.pdf](Madhyasth-Darshan/KD-karm%20darshan%20v5.pdf) | *Manav Karm Darshan* (Hindi, v5); retained with the active [KD translation workspace](Madhyasth-Darshan/KD-Karm-Darshan-English/README.md), including its generated English and interleaved Hindi-English review PDFs; all four active-translation PDFs are recorded in `r2-artifacts.json` and intentionally remain in Git |
| **MSM** | [MSM-manav-sanchetnavaadi-manovigyan.pdf](Madhyasth-Darshan/MSM-manav-sanchetnavaadi-manovigyan.pdf) | *Manav Sanchetnavadi Manovigyan* (*मानव संचेतनावादी मनोविज्ञान*; Hindi, 2008 OCR edition) by A. Nagraj; official published-book download |
| **AA** | [AA-avartanshil-arthashastra.pdf](Madhyasth-Darshan/AA-avartanshil-arthashastra.pdf) | *Avartansheel Arthshastra* (*आवर्तनशील अर्थशास्त्र*, cyclical economics; Hindi, 2024 printing, earlier editions 2001 and 2009; 164 PDF pages; printed page + 10 = PDF position) by A. Nagraj; official published-book download, retained with the active [AA translation workspace](Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/README.md) |
| **KD-Karm-Darshan-English** | [KD-Karm-Darshan-English/](Madhyasth-Darshan/KD-Karm-Darshan-English/README.md) | Full-book working English translation (front matter + ch. 1–3); not a published translation |
| **MSM-Manav-Sanchetnavadi-Manovigyan-English** | [MSM-Manav-Sanchetnavadi-Manovigyan-English/](Madhyasth-Darshan/MSM-Manav-Sanchetnavadi-Manovigyan-English/README.md) | Page-aligned translation workspace and source images; setup only, with no English translation yet |
| **AA-Avartansheel-Arthshastra-English** | [AA-Avartansheel-Arthshastra-English/](Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/README.md) | Page-aligned working English translation of the whole book (first pass), source images, glossary, term log, review ledger, an index of unclear passages, and a side-by-side Hindi-English review PDF built by `Scripts/_aa_build_hindi_english_pdf.py`; not a published translation |

## Advaita-Vedanta/

| Tag | File | Notes |
|-----|------|-------|
| **BU** | [BU-Brihadaranyaka-Upanishad-Madhavananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/BU-Brihadaranyaka-Upanishad-Madhavananda.pdf) | Swami Madhavananda translation |
| **TU** | [Eight-Upanishads-Vol1-KU-TU-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/Eight-Upanishads-Vol1-KU-TU-Gambhirananda.pdf) | Gambhirananda, *Eight Upanishads* (Advaita Ashrama; [2-vol. text PDF on Archive.org](https://archive.org/details/eight-upanishads-with-the-commentary-of-s-swami-gambhirananda)). Vol. I: Isa, Kena, Katha, Taittiriya; Vol. II: Aitareya, Mundaka, Mandukya, Prasna — both volumes in one file (719 pp.). **KU** begins at p. 97; **TU** at p. 237 |
| **KU** | [Eight-Upanishads-Vol1-KU-TU-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/Eight-Upanishads-Vol1-KU-TU-Gambhirananda.pdf) | same as TU |
| **MU** | [MU-Mandukya-Upanishad-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/MU-Mandukya-Upanishad-Gambhirananda.pdf) | With Gaudapada Karika; Swami Gambhirananda |
| **CU** | [CU-Chandogya-Upanishad-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/CU-Chandogya-Upanishad-Gambhirananda.pdf) | Swami Gambhirananda translation |
| **BG** | [BG-Bhagavad-Gita-Shankara-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/BG-Bhagavad-Gita-Shankara-Gambhirananda.pdf) | Shankara commentary; Swami Gambhirananda |
| **BSB** | [BSB-Brahma-Sutra-Bhashya-Gambhirananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/BSB-Brahma-Sutra-Bhashya-Gambhirananda.pdf) | *Adhyasa Bhashya* is the preamble |
| **VC** | [VC-Vivekachudamani-Madhavananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/VC-Vivekachudamani-Madhavananda.pdf) | Swami Madhavananda translation |
| **DDV** | [DDV-Drig-Drishya-Viveka-Nikhilananda.pdf](https://analyticmadhyasthdarshan.org/References/Advaita-Vedanta/DDV-Drig-Drishya-Viveka-Nikhilananda.pdf) | Swami Nikhilananda translation |

## Science (open-access papers)

| Tag | File | Notes |
|-----|------|-------|
| **Chalmers 1995** | [Facing Up to the Problem of Consciousness](https://consc.net/papers/facing.pdf) | Link only. Copyright work; the author's own site offers it for reading and records no licence to copy it. Quotes are checked against the free online copy. |
| **Crockett 2013** | [Crockett-2013-Models-of-Morality.pdf](https://analyticmadhyasthdarshan.org/References/Science/Crockett-2013-Models-of-Morality.pdf) | Open access, CC BY |
| **Nagel 1974** | [What Is It Like to Be a Bat?](https://doi.org/10.2307/2183914) | Link only. Copyright work; no open licence is recorded for it. Quotes are checked against the free online copy. |
| **Strawson 2006** | [Realistic Monism](https://doi.org/10.1075/aicr.75.06str) | Link only. Copyright work; no open licence is recorded for it. Quotes are checked against the free online copy. |
| **Ashtekar and Singh 2011** | [Loop Quantum Cosmology: A Status Report](https://arxiv.org/abs/1108.0893) | Link only. arXiv non-exclusive licence, which lets arXiv distribute it and nobody else. |
| **Carroll 2010** | [Author's article](https://www.preposterousuniverse.com/blog/2010/02/22/energy-is-not-conserved/) | Link only. Copyright work; no open licence is recorded for it. A dated Web Archive copy is on record. |
| **Friston 2010** | [The free-energy principle](https://doi.org/10.1038/nrn2787) | Link only. Copyright Macmillan, all rights reserved (statement in the PDF). |
| **Guth 2007** | [Eternal inflation and its implications](https://arxiv.org/abs/hep-th/0702178) | Link only. The arXiv record shows no licence. |
| **Feynman 1964** | [The Principle of Least Action](https://www.feynmanlectures.caltech.edu/II_19.html) | Link only. Copyright California Institute of Technology, Gottlieb and Pfeiffer. |

## Physics teaching resources (external)

The external quantum-number clarification used by the Jeevan activities research note is registered under [physics teaching resources](NOT-DOWNLOADED.md#physics-teaching-resources--external-only): Donald R. Sadoway, MIT OpenCourseWare, *Introduction to Solid State Chemistry*, session 6, transcript pp. 2–3. It is linked to the publisher rather than mirrored.

The [physical-dynamics technical note](../Studies/A-State-Dynamic-Model-Of-Coexistence/Technical-Note-Physical-Dynamics-And-Unit-Activity.md) uses the registered MVD and SB primary PDFs together with external mechanics and stability sources: David Tong's Lagrangian and Hamiltonian chapters, Sussman and Wisdom's Hamiltonian mechanics chapter, Matthew Evans's damped-oscillation lecture, and Russ Tedrake's Lyapunov analysis. Their canonical links are registered in [physics teaching resources](NOT-DOWNLOADED.md#physics-teaching-resources--external-only).

## AI assistant research (external)

The [personal AI assistant technical note](../Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-The-Personal-AI-Assistant.md), a companion to *Artificial Intelligence and Coexistence*, uses the registered MVD, JV, and KD primary PDFs. Its eleven external research and guidance sources cover artificial-consciousness indicators, embodied sensor input, workplace assistance, sycophancy, generative-AI risks, engagement incentives, humanitarian concerns about autonomous weapons, retrieval-augmented generation, citation evaluation, and educational outcomes with and without AI assistance. Canonical links are recorded in [AI assistant research](NOT-DOWNLOADED.md#ai-assistant-research--external-only). The separately registered official published-books listing supplies a starting inventory for the proposed primary-corpus audit; the repository collection is not asserted to be complete. The parent study adds four external works on computing, philosophy of mind, and AI safety (Turing 1950, Searle 1980, Amodei et al. 2016, Bender et al. 2021), recorded in the same section. No new reference payloads are mirrored.

The [technical note on the 122 activities](../Studies/Artificial-Intelligence-And-Coexistence/Technical-Note-AI-And-The-122-Activities-Of-Jeevan.md), a second companion to the same study, uses the registered MVD, AVD, SB, and JV primary PDFs, the KD and AA sources with their working translations, and the Hindi MSM. It shares three external sources with the assistant note (Kestin et al. 2025, Bastani et al. 2025, Gao et al. 2023) and adds thirteen on AI research, recorded in the same section, and eight on energy, physics, and physiology, recorded in [energy, physics, and physiology for the AI activities note](NOT-DOWNLOADED.md#energy-physics-and-physiology-for-the-ai-activities-note--external-only). No new reference payloads are mirrored.

## Modern-Philosophy/

| Tag | File | Notes |
|-----|------|-------|
| **Frankish 2016** | [Illusionism as a Theory of Consciousness](https://keithfrankish.com/eprints/Frankish_2016_Illusionism_as_a_theory_of_consciousness_eprint.pdf) | Link only. Copyright Imprint Academic; the author's own site offers the accepted version for reading. |
| **Limanowski and Blankenburg 2013** | [Limanowski-Blankenburg-2013-Minimal-Self-Models-Free-Energy-Principle.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Limanowski-Blankenburg-2013-Minimal-Self-Models-Free-Energy-Principle.pdf) | Open access |
| **Melloni et al. 2025** | [Melloni-et-al-2025-Adversarial-Testing-Consciousness-Theories.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Melloni-et-al-2025-Adversarial-Testing-Consciousness-Theories.pdf) | CC BY 4.0; Europe PMC mirror |
| **SEP Aesthetics of the Everyday** | [SEP entry](https://plato.stanford.edu/archives/fall2026/entries/aesthetics-of-everyday/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **SEP Concept of the Aesthetic** | [SEP entry](https://plato.stanford.edu/archives/spr2026/entries/aesthetic-concept/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **SEP Definition of Art** | [SEP entry](https://plato.stanford.edu/archives/fall2026/entries/art-definition/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **SEP Environmental Aesthetics** | [SEP entry](https://plato.stanford.edu/archives/fall2026/entries/environmental-aesthetics/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **SEP Kant Aesthetics** | [SEP entry](https://plato.stanford.edu/archives/fall2026/entries/kant-aesthetics/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **SEP Moral Psychology** | [SEP entry](https://plato.stanford.edu/entries/moral-psych-emp/) | External canonical page; electronic redistribution is not permitted |
| **Tufft et al. 2024** | [Tufft-et-al-2024-Flow-Active-Inference.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Tufft-et-al-2024-Flow-Active-Inference.pdf) | Open access |
| **McTaggart 1908** | [McTaggart-1908-The-Unreality-of-Time.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/McTaggart-1908-The-Unreality-of-Time.pdf) | R2 PDF generated from the public-domain Wikisource transcription; original HTML retained privately |
| **Hashemi 2025** | [How to Understand Russellian Panpsychism](https://doi.org/10.1007/s10670-024-00877-6) | Link only. No open licence is recorded for the published article. |
| **Whitehead 1929** | [Whitehead-1929-Process-and-Reality.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Whitehead-1929-Process-and-Reality.pdf) | 1929 Macmillan edition (public domain) |
| **Russell 1921** | [Russell-1921-The-Analysis-of-Mind.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Russell-1921-The-Analysis-of-Mind.pdf) | Public domain |
| **Russell Basic Writings** | [Russell-Basic-Writings.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Russell-Basic-Writings.pdf) | NDL Ethiopia mirror; public-domain anthology |
| **Mach 1914** | [Mach-1914-The-Analysis-of-Sensations.pdf](https://analyticmadhyasthdarshan.org/References/Modern-Philosophy/Mach-1914-The-Analysis-of-Sensations.pdf) | Open Court translation (public domain) |

## Applied-Studies/

| Tag | File | Notes |
|-----|------|-------|
| **MD-TOPOS** | [MD_TOPOS.pdf](https://analyticmadhyasthdarshan.org/References/Applied-Studies/MD_TOPOS.pdf) | Meena, B. (2025). *Minimal Decidable Site for the Madhyasth–Darshan Classifying Topos via Single-Flag Morleyisation*. Zenodo preprint, [DOI 10.5281/zenodo.16786431](https://doi.org/10.5281/zenodo.16786431); CC BY-NC-SA 4.0 |

## Comparative-Philosophy/

| Tag | File | Notes |
|-----|------|-------|
| **AV** | [SEP entry](https://plato.stanford.edu/archives/fall2026/entries/shankara/) | Link only; redistribution is not permitted. Quotes are checked against this dated edition. |
| **Poorvam Rasa** | [Publisher article](https://poorvam.com/article.php?slug=s-dh-ra-kara-a-underlying-process-for-experiencing-rasa) | Link only. Copyright work; no open licence is recorded for it. A dated Web Archive copy is on record. |
| **SEP Natural Law Ethics** | [SEP entry](https://plato.stanford.edu/entries/natural-law-ethics/) | External canonical page; electronic redistribution is not permitted |
| **SEP Theological Voluntarism** | [SEP entry](https://plato.stanford.edu/entries/voluntarism-theological/) | External canonical page; electronic redistribution is not permitted |
| **SV** | [SV-Vivekananda-Practical-Vedanta.pdf](https://analyticmadhyasthdarshan.org/References/Comparative-Philosophy/SV-Vivekananda-Practical-Vedanta.pdf) | *Practical Vedanta* and nine other lectures, *Complete Works*, Volume 2; public domain. Set from the [Wikisource transcription](Comparative-Philosophy/SV-Vivekananda-Practical-Vedanta.md) |
| **Bhattacharya** | [Bhattacharya-Jeevan-And-Brain-Relationship.pdf](https://analyticmadhyasthdarshan.org/References/Comparative-Philosophy/Bhattacharya-Jeevan-And-Brain-Relationship.pdf) | *The Relationship of Jeevan and Brain*; author-supplied copy published with permission; secondary exposition of Nagraj's works |
