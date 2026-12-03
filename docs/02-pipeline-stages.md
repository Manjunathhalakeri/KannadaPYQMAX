# 02 · Pipeline stages (General Science reference run)

All paths are relative to `E:\History_Kannada_Book\work\sci` unless stated. "Agent" means an AI sub-agent given a
brief from `briefs/science/` and a small input file; it writes one output file.

## The 16 chapters

| Code | English title | Scope (short) |
|---|---|---|
| S01 | Measurement, Units and Scientific Instruments | SI/CGS units, instruments, scalars and vectors |
| S02 | Motion, Force, Gravitation, Work-Energy and Fluids | mechanics, pressure, density, buoyancy, viscosity |
| S03 | Heat, Thermodynamics, Waves and Sound | temperature, heat transfer, waves, sound |
| S04 | Light and Optics | reflection, refraction, lenses, eye, instruments |
| S05 | Electricity, Magnetism and Electronics | current, circuits, magnets, motors, semiconductors |
| S06 | Modern Physics and Nuclear Science | photoelectric, radioactivity, fission, fusion |
| S07 | Matter, Atomic Structure, Periodic Table and Bonding | gas laws, atoms, periodic trends, bonds, mole concept |
| S08 | Reactions, Acids-Bases-Salts, Solutions, Electrochemistry | reaction types, pH, salts, electrolysis |
| S09 | Metals, Non-metals, Carbon, Fuels and Everyday Chemistry | alloys, ores, hydrocarbons, polymers, fuels |
| S10 | Cell, Tissues, Genetics and Evolution | cell biology, DNA, Mendel, evolution |
| S11 | Plant Science | plant kingdom, photosynthesis, hormones |
| S12 | Animal Kingdom and Human Body Systems | phyla, organ systems, hormones, blood groups |
| S13 | Diseases, Health, Nutrition and Vitamins | pathogens, deficiency diseases, vaccines |
| S14 | Environment, Biodiversity and Ecology | ecosystems, pollution, conservation |
| S15 | Space, Astronomy, Defence and Atomic Programmes | ISRO, missiles, DRDO, nuclear programme |
| S16 | IT, Biotechnology, Emerging Technology and Scientists | computers, AI, biotech, inventions, Nobel prizes |

The full list with scopes is in `briefs/science/chapters.txt`.

## Stage 1 · Parse sources into records

* Scripts: `parse_rly.py` (railway-style source with "Subject - Name (total Q - n)" section headers and
  `Ans: (X)` lines), `parse_misc.py` (generic parser for numbered MCQs with `(a)` to `(d)` or `(A)` to `(D)` options),
  both reading `txt_*.txt` (text extracted from source PDFs; not in repo).
* Output: `raw_*.jsonl`, one JSON record per question with `stem`, `opts`, `ans`, `tags`, `expl`, `src`, `lang`.
* Notes: ligature artefacts (`¿`, `À`) are repaired; question numbers must be sequential inside a block, and a
  block is accepted only if it has an `(a)` and a `(d)` option.

## Stage 2 · Unify and find repeats

* Script: `unify.py`
* Concatenates all raw files in a fixed order, assigns `G00001...`, normalises tags and answers
  (answer letters lower-case, `?` when unknown), marks `bad` records (empty stem or fewer than two options).
* Repeat detection uses rare-token overlap (Jaccard similarity on stem and on stem+options):
  * `js >= 0.9 and jt >= 0.88` and same answer content (or option overlap >= 0.85) → **auto-merged cluster**
    (`dedup_auto.json`; the first id is kept, the rest are removed and their tags merged).
  * `js >= 0.6 and jt >= 0.5` → **candidate pair** written to `cand_pairs.jsonl` for an agent to judge.
* Output: `unified.jsonl`, `dedup_auto.json`, `cand_pairs.jsonl`.

## Stage 3 · Classify into chapters

* Script: `mkcls.py` pre-maps records from sources that already carry a clear sub-subject (for example
  "Physics - Waves" → S03) using a lookup table (`pre_map.json`), and writes the rest to `cls/in_NN.txt`
  (220 lines per file: `gid | stem (170 chars) | options`).
* Agents: brief `brief_cls.md`. One output line per input line: `gid | Sxx` (or `gid | X` for non-science).
  Rules: judge by the *fact tested*; computer, internet, telecom and AI go to S16; "who invented/discovered"
  goes to S16 unless it clearly tests the underlying concept; when truly ambiguous choose the chapter a student
  would look in first.
* Output merged into `cls_map.json`.

## Stage 4 · Judge repeat candidates

* Script: `prep_ch.py Sxx` builds `dedup/cand_Sxx_NN.txt` (130 pairs per file, each question shown once with source,
  tags, stem, options, printed answer).
* Agents: brief `brief_dd.md`. Verdict per pair:
  * `REMOVE | later | earlier | reason` – same question, same answer content; later one deleted, tags merged.
  * `SEE | later | earlier | reason` – same underlying fact but different form; later one kept, its explanation
    becomes "see question N".
  * KEEP – no line written.
  * Tie-break rules: unsure between SEE and KEEP → KEEP; unsure between REMOVE and SEE → SEE. Never two lines for
    the same later id; follow chains to the first question.
* Output: `dedup/dd_*.txt`.

## Stage 5 · Structure each chapter

* Script: `mkst.py Sxx` merges auto and agent repeat decisions into `dedup_Sxx.json` and writes `st/in_Sxx.txt`
  (short form, chunked into `st/in_Sxx_NN.txt`).
* Agents: brief `brief_st.md` (with `brief_st1.md` and `brief_st2.md` for the chunked variants). Three jobs:
  1. leftover repeats (REMOVE/SEE),
  2. wrong-chapter items (`MOVE | gid | Syy | reason`, or `X` for not science),
  3. 4 to 10 teaching-order sub-topics (`TOPIC | n | Kannada title | English title`) and a `SUB | gid | n` line for
     every remaining question.
  Integrity check: SUB lines + REMOVE + MOVE = number of input questions.
* Script: `merge_st.py Sxx` merges chunk outputs into `st/out_Sxx.txt`.

## Stage 6 · Author the entries (the expensive stage)

* Script: `mkau.py Sxx` produces `au/in_Sxx_NN.txt` (about 22 questions per file, in sub-topic order, with the
  printed answer, the source's own explanation as a *hint*, and any `SEE:` pointer) and `au/topics_Sxx.json`.
* Scheduler: `next_au.py N [chapters]` hands out the next N jobs (two input files of one chapter each) and marks
  them claimed in `au_launched/`.
* Agents: brief `brief_au.md`. They write `au/out_Sxx_NN.txt` in the entry grammar and a `flags_Sxx_NN.txt` with
  `GID | printed x | correct y | reason` for wrong printed answers, `GID | DROP | reason` for unusable questions and
  `GID | NOTE | reason` for arguable ones. The full rules are in [03-rules-and-conventions.md](03-rules-and-conventions.md).

## Stage 7 · Assemble a chapter

* Script: `assemble_ch.py Sxx` reads all `au/out_Sxx_NN.txt`, **rejects** entries that are malformed (not 4 or 5
  options, not exactly one `ANS:` line, no `E:` line, or an `ANS` text that is not one of the options), orders the
  rest by sub-topic, inserts `### n.m Title` headings, writes `book/Sxx/src_Sxx.txt`, `dd.txt` (SEE lines) and
  `meta.txt`, then calls `../conv.py` which produces `q_Sxx.md`, `a_Sxx.md`, `points_Sxx.md`.

## Stage 8 · Build the chapter PDF

* Scripts: `build3sc.py Sxx` (Kannada), `build3sf.py Sxx` (Kannada, numericals removed), `build3se.py Sxx` (English),
  each calling `build_book_c.py` / `build_book_en.py` to create one self-contained HTML (three-column, US-Letter-ish
  page 197.6 mm × 279.4 mm, the answer directly under every question), then `printretry.ps1` to print it to PDF
  with headless Chrome (retrying; Chrome must be closed first), then `pymupdf` to save `chSxx_<suffix>_raw3.pdf` and
  `chSxx_<suffix>_meta.json` (title, question count, exam tags used for the front-page table).
* Environment switches: `DEDUP` (path to `dd.txt`), `INLINE=1` (answers under each question), `MNEM`,
  `NUMDROP` (see [05-numerical-removal.md](05-numerical-removal.md)), `DUMPJSON`.

## Stage 9 · Finish the whole book

* Script: `finish_sc.py` (Kannada), `finish_se.py` (English): `KEYSUF=<suffix> python finish_se.py book <out.pdf>`.
* Builds the front page (chapter index with start pages and question counts, and an "exams covered" table whose rows
  are derived from the exam tags by pattern rules), prints it, then for each chapter applies `postc.py`
  (author photos in free column space, diagonal watermark, top-right header, footer with page number and link),
  appends a full-page photo page, and writes PDF bookmarks. Page numbers are continuous across the whole book.

## Other subjects

The same stages exist for History, Geography and Economy with their own schedulers and chunk makers in
`scripts/<subject>/` (the Geography and Economy briefs are almost the same text with the subject wording changed;
History has extra briefs for tables, `brief_tb`, and extras, `brief_ex`). Polity was built earlier, chapter by chapter,
with the scripts in `scripts/common/` (Kannada and English finishers `finish_pc.py`/`finish_pi.py` and
`finish_en_pol.py`). The docs in this repository describe the Science run in detail because it is the most recent and
the one whose steps were fully recorded; for the other subjects, read their briefs and scripts.
