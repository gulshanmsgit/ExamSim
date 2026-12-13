# FDA / SDA 2027 (KEA Group-C) – previous-year analysis and plan for a new exam mode

Written 10 Dec 2026. Exams: Kannada language test 8 Jan 2027 (only if Kannada was not a 1st/2nd language in SSLC),
**FDA 10 Jan 2027** (Paper 1 10:30–12:30, Paper 2 14:30–16:30), SDA 17 Jan 2027. Each paper 100 Q / 100 marks / 2 h,
OMR with 4 options + 5th circle to skip; −0.25 for a wrong answer **and** for an unshaded question; 35 % to qualify;
rank = Paper 1 + Paper 2.

## 1. Sources (all from cetonline.karnataka.gov.in, KEA's QP2024–QP2026 pages)

| Set | Papers | Where |
|---|---|---|
| KEA Group-C GK (2025–26) | HK 21-12-25, HK 22-02-26, NHK 11-01-26, NHK 25-01-26, HK 09-05-26, NHK 10-05-26, HK 04-07-26 | `sources/pyq/*.pdf` (older sessions) |
| KEA Group-C KEC (Kannada-English-Computer) | HK 21-12-25, HK 22-02-26, HK 27-04-26, NHK 11-01-26, NHK 25-01-26, NHK A&B 26-04-26 | same |
| 2024 Group-C style | Legislative Council Asst P1 + P2, VAO P1, GTTC Asst GK, Data Entry P1/P2 | same |
| **New (downloaded 6 Dec)** | **KEA SDA GK 26-10-2026, KEA SDA KEC 27-10-2026**, VAO GK NHK/HK, VAO KEC NHK/KK, Land Surveyor GK NHK, Agriculture GK ×2, police CPC/CAR-DAR GK ×4, NWKSRTC P1, GTTC Officer GK 2024, compulsory-Kannada papers ×4, SDA keys ×2 | `sources/pyq/fda2026/` (git-ignored) |

`land26_gk_hk_24oct` is the Land Surveyor *subject* paper (KEA file name `…_P2_…`), not GK – left out.
Police papers are left out of the counts (different syllabus) but are usable GK practice.

## 2. Method (re-runnable: `tools/fda_analysis/`)

1. OCR: `fast_ocr.py` (RapidOCR, 8 workers, removes KEA's red watermark, ignores the sideways margin text).
2. GK papers are written **in syllabus blocks** (e.g. Q1–17 science, Q21–31 mental ability, Q42–60 history …), so each paper
   was tagged block by block: 9 papers by hand (`gk_tally.tsv`), the SDA 26-10-2026 paper from its block order.
   `tag_gk.py` (keywords + block smoothing) reproduces the hand totals within ~2 Q per area per paper on 900 questions.
3. KEC papers: fixed layout **Q1–35 Kannada, Q36–70 English, Q71–100 Computer** (all 10 papers). English/computer sub-topics
   hand-tagged on 6 papers (`kec_tally.tsv`); Kannada sub-topics read from the page images of the SDA 27-10-2026 paper (`kan_sda.txt`).
4. The 2026 Sep–Oct papers are watermarked; only ~50 % of their questions OCR cleanly, so their script counts
   (`gk_new.tsv`, `kec_new.tsv`, `tag_units.py`) are used only as a cross-check, not in the averages.

## 3. Paper 1 – General Knowledge: what KEA asks (10 papers, average per 100 Q)

| FDA syllabus item(s) | Avg Q | Range | Priority |
|---|---|---|---|
| General science (2) | 14 | 10–17 | must |
| Current events (1) – last 12 months, Karnataka + national | 13 | 7–16 | must |
| History of India (5, 6) | 13 | 8–17 | must |
| Mental ability + SSLC arithmetic (8, 15) | 12 | 6–16 | must (FDA only – SDA paper had ~6) |
| Geography – India + Karnataka (3) | 10 | 5–15 | must |
| Constitution & public administration (7) | 9 | 7–12 | must |
| Rural development, Panchayat Raj, co-operatives (12) | 5 | 1–8 | important |
| Karnataka history, social & cultural history (6, 9) | 5 | 3–7 | important |
| Indian economy (part of 11) | 5 | 1–9 | important |
| Environment (14) | 4 | 0–8 | important |
| Karnataka economy (11) | 2 | 0–5 | revise |
| Social science / society (4) | 2 | 0–4 | revise |
| S&T in governance (13) | 1 | 0–2 | revise |
| Land reforms & social change (10) | 0.5 | 0–3 | revise |
| (unreadable in OCR) | 4 | | |

Observations: the six "must" areas are ~71 % of the paper. Karnataka items appear inside other blocks too
(Karnataka GI tags, rivers, dams, Panchayat Act sections, Karnataka budget schemes, Kannada awards).
Question style: mostly statement-based ("which is/are correct"), List-I/List-II matching, chronological order,
assertion–reason; mental ability = series, coding, ratio/percentage, interest, time-work, clocks, directions, Venn.

## 4. Paper 2 – Kannada, English, Computer

**Layout is fixed: 35 Kannada + 35 English + 30 Computer.**

English (6 papers, avg of 35): grammar 13 (articles, prepositions, tenses, question tags, degrees, adjectives/adverbs,
conjunctions, interjections) · vocabulary 11 (synonyms, antonyms, idioms/phrasal verbs, one-word, spelling, prefixes, homonyms)
· passage/cloze, sentence rearrangement, figures of speech 5 · error spotting/punctuation 3 · voice + reported speech 3.

Computer (6 papers, avg of 30, ~6 unreadable): hardware, memory, number systems, logic gates 6 · MS Office/Google Workspace,
shortcut and function keys 5 · software, OS, DBMS, programming basics 5 · internet, e-mail, networking 5 ·
security, IT Act, AI tools, abbreviations 3. Karnataka-specific: **Nudi** (keyboard layout, compatibility) appears in most papers.

Kannada (KEA SDA 27-10-2026, all 35 read): **all grammar, no literature/authors** – parts of speech (naamapada, sarvanama,
avyaya, dhatu, kriyapada) 7, alphabet (gunitakshara, uchcharana sthana, karkasha) 3, sentence rearrangement 3, sandhi 2,
linga/vachana 2, jodunudi 2, gramya–granthika 2, English→Kannada proverbs 2, and one each: vibhakti/karaka, dhatu meanings,
letter salutations, poem-line order, English→Kannada word, punctuation, chandassu/prasa, Kannada numerals, karmani prayoga,
alankara, spelling, artha vyatyasa.

## 5. What ExamSim already has

* Paper 1: KRIES Paper 1 = **the same 15 items A–O in the same order** (`tools/kries_p1.py`, packs `p1-kries-a…o`, ~4,265 Q,
  Kannada, KEA style, with 211 real KEA 2026 GK questions) + GPSTR GK and monthly current affairs (Jan–Oct 2026).
* Paper 2: GPSTR `P1 · General Kannada` (560 Q – varnamale, naamapada/sarvanama, kriyapada, linga-vachana-vibhakti, sandhi,
  samasa, krudanta/taddhita, jodunudi/nudigattu/gaade, avyaya, vakya, lekhana chihne), `P1 · General English` (520 Q),
  `P1 · Computer Literacy` (560 Q incl. Nudi & Baraha, Google platform, cyber law).
* App: exam modes (`EXAMS` in index.html), scoping by name (`ownExam`), negative marking with a blank penalty and option E.

## 6. Plan for the FDA mode (steps, in order)

**Status 10 Dec 2026: steps 1–3 pushed (8d85c0d); steps 4–6 pushed (aa68d2c).**
* Study plan banner: the Plan page shows Paper 1 weightage. It lists the average questions per area, the range, and ↑/↓ for
  the last 4 papers, computed from `fda_analysis/gk_tally.tsv` by `make_fda_plan.py` (studyPlan.trend). A plan imported
  earlier gets the trend from the pack on the site.
* Step 4, more papers: KEA 2026 GK-1 NHK 11-01-2026 is typed in full (`pyq_kea2026_gk_nhk1.py`, 93 Q, 7 skipped).
  Answers were worked out by ExamSim, because KEA published no key. Its loose copies in `p1_kx_pyq26.py` are skipped
  automatically. Still loose-only: GK-2 NHK 25-01, GK-1 HK 22-02, GK-2 HK 09-05, GK-3 NHK 10-05.
* Step 4 (part): the SDA GK 26-10-2026 and SDA KEC 27-10-2026 papers are typed in full, both version A1
  (`tools/pyq_sda2026_gk.py`, `pyq_sda2026_kec.py`). Answers come from KEA's key of 28 Oct, revised 4 Nov
  (`pyq_sda2026_keys.py`). Both papers are in pyq-p1 and in the KRIES/FDA previous-year sets
  (`kries_p1.PYQ_ITEMS` +100). The other 2025–26 FDA/SDA papers are still to type.
* Step 5: `tools/build_fda_mocks.py` → packs/fda-mock-papers.json, subject `FDA Full Mock Papers`.
  * Real KEA papers kept whole: 6 GK and 3 KEC.
  * FDA Mock Sets 1–3, Paper 1 and Paper 2. Answers are balanced 25/25/25/25, and the seed is retried until no
    assertion–reason run has all the same answers.
* Step 6: `tools/p1_ca_2026_f.py` adds November 2026 and December 2026 (to the 10th), each 30 Karnataka +
  10 National, in p1-ca and KRIES/FDA A.
* Exam mode `fda` in index.html: names containing "FDA" are FDA-only, and the paper labels in FDA mode read
  "Paper 1 · General Knowledge" / "Paper 2 · Kannada, English, Computer".
* `tools/fda_subjects.py` defines the subjects; `tools/build_fda.py` builds the 18 packs: p1-fda-a…o (4,108 Q) and
  p2-fda-k/e/c (1,885 Q, including 180 new questions in p2_fda_kan/eng/comp.py and 200 real KEA KEC questions).
* The study plan comes from `tools/make_fda_plan.py`, written to packs/fda-2027-plan.json: 11 Dec – 9 Jan, 139 rows, and the
  marks/weights pills.
* Paper 2 practice papers (13 Dec 2026): `tools/p2p_k1…5.py` (Q1–35 Kannada), `p2p_e1…5.py` (Q36–70 English) and `p2p_c1…5.py`
  (Q71–100 Computer) hold 500 new KEA-pattern questions. Each entry is `num: (question, [4 options], answer index, explanation)`.
  The explanations name options by their text, never by letter, and say why each wrong option is wrong. There are no answer hints
  in brackets. `build_fda_mocks.practice_papers()` puts them in the topic
  'Paper 2 – Practice Papers (new KEA-pattern questions)' of fda-mock-papers.json. A paper is left out until all 100 are present.
* To rebuild: `python tools/build_fda.py`, then `python tools/make_fda_plan.py`, `python tools/make_index.py` and
  `python tools/check_packs.py`.

1. **Exam mode** – add `fda: { name: 'FDA / SDA 2027 (KEA Group-C)', short: 'FDA', doc: 'studyPlan-fda', file: 'fda-2027-plan.json' }`
   to `EXAMS`; extend `ownExam` so names with **FDA** (or SDA) are FDA-only (keeps GPSTR/KRIES/FDA apart, owner's 21 Nov rule);
   default to the subject-wise view.
2. **Paper 1 subjects** – `tools/fda_p1.py` (copy of `kries_p1.py`): 15 subjects `P1 · FDA A – Current Affairs` … `P1 · FDA O – Mental
   Ability`, plan IDs `P1-F<letter>-NN`, pulling the KRIES A–O sets (no new writing needed); build keys `p1-fda-a…o`; add to
   check_packs `REUSE`. Weightage pills from section 3.
3. **Paper 2 subjects** – `P2 · FDA – General Kannada / General English / Computer Knowledge`, pulling the GPSTR Kannada, English and
   Computer Literacy sets, plus new gap topics:
   * Kannada: gramya–granthika, artha vyatyasa, alankara & chandassu basics, karmani prayoga, Kannada numerals, patra lekhana
     salutations, English→Kannada proverbs/words, poem/sentence rearrangement.
   * English: synonyms & antonyms, one-word substitution, spelling, idioms & phrasal verbs, articles & prepositions,
     question tags, error spotting, sentence rearrangement/cloze.
   * Computer: number systems & logic gates, DBMS basics, MS Office + Windows shortcut/function keys, Google Workspace,
     ERP/cloud/AI tools, IT Act & security, abbreviations.
4. **Real previous-year papers as full mocks** – type the KEA Group-C papers (from the page images, KEA's wording):
   SDA GK 26-10-2026 and SDA KEC 27-10-2026 first (official key: check which booklet/version the downloaded RPC key covers before
   marking answers official), then the 7 GK + 6 KEC 2025–26 papers (answers "worked out by ExamSim; not KEA's official key" where no key).
   Subject `P1/P2 · FDA – Previous-Year Papers`, each paper a 100-Q, 2-h set.
5. **FDA mock papers** – `FDA Mock Set 1–3`, each Paper 1 (blocks in the section-3 proportions) + Paper 2 (35/35/30), marking
   +1 / −0.25 wrong / −0.25 blank, option E to skip; result screen shows the 35 % line and the combined P1+P2 total.
6. **Current affairs Nov–Dec 2026** (13 Q per paper) – monthly modules like `p1_ca_2026_*` (30 Karnataka + 10 national).
7. **Study plan** – `tools/make_fda_plan.py` → `packs/fda-2027-plan.json`: 11 Dec – 9 Jan, time split by the weights above
   (P1 ~65 %, P2 ~35 %), mock days on 3, 6 and 8 Jan; run `make_index.py`, `check_packs.py`, sw bump, test in the preview, commit, push.
8. Optional: Kannada language test (8 Jan) practice set from the 4 compulsory-Kannada papers – only if the owner needs it.

Re-run the analysis: `python -I tools/fda_analysis/report.py` (hand tallies) or `tag_gk.py` / `tag_units.py` on new OCR drafts.
