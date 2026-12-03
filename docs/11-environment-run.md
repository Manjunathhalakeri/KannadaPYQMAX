# 11 · The Environment and Ecology run

The fifth subject built with the pipeline, and the second in which the whole thing was repeated from raw PDFs to
two finished books in one go. It follows [02-pipeline-stages.md](02-pipeline-stages.md) with the differences below.

## Sources
| Source | Pages | Parsed | Notes |
|---|---|---|---|
| YCT, *Environment & Ecology: Chapterwise and Sub-topicwise Solved Papers* (UPSC and state PSC papers) | 160 | 1,168 questions | each question has exam tags (for example `UPPCS (Pre) G.S 2022`) and an inline `Ans : (x)` explanation |
| PW OnlyIAS, *Environment & Ecology* (2nd edition) | 162 | 443 questions | the explanation follows `Ans:`; **no exam tags are printed**, so these questions carry the tag `Model` |

## Parsing (`scripts/environment/parse_env.py`)
* Text extracted with `pymupdf` page by page into `txt_1588.txt` and `txt_pw.txt` (not in this repo).
* Header and footer junk removed (publisher banners, running titles, bare page numbers), tabs turned into spaces.
* The PW contents pages are cut off before parsing (parsing starts at the first question page).
* The generic inline parser `parse_inline` from the Science run (`parse_misc.py`) does the rest; a small post-step
  strips a section heading that leaked into the first question of a section ("Ecology & Ecosystem A. Ecology 1. Who ...").
* **Known loss:** about 33 YCT questions could not be parsed. In the case examined the option (d) line is missing from
  the PDF's own text layer, so the question has only three options. Questions need 4 or 5 options, so they are skipped.
  (1,611 records were parsed; 1,570 remained after exact repeats were merged.)

## Chapters
Nine chapters, codes `V01` to `V09` (the letter `V` avoids a clash with the Economy codes `E01` to `E15`):

| Code | Chapter | Questions in the book |
|---|---|---|
| V01 | Ecology and Ecological Concepts | 43 |
| V02 | Ecosystems, Energy Flow and Biogeochemical Cycles | 119 |
| V03 | Biodiversity and Its Conservation | 166 |
| V04 | Forests, Wildlife and Conservation Programmes | 139 |
| V05 | Protected Areas, Wetlands, Coral Reefs and Mangroves | 242 |
| V06 | Pollution and Waste Management | 209 |
| V07 | Climate Change, Greenhouse Gases and Ozone Layer | 217 |
| V08 | Environmental Legislation, Policies and International Conventions | 118 |
| V09 | Sustainable Development, Renewable Energy and Miscellaneous | 201 |
| | **Total** | **1,454** |

The chapter list with scopes is `briefs/environment/chapters.txt`; the classification brief is
`briefs/environment/brief_cls.md`. International conventions (Ramsar, CITES, Basel, CBD ...) are placed in V08 and
the UNFCCC/COP material in V07, whatever their topic.

## What was reused and what was adapted
* `mkenv.py` generated the environment scripts and briefs from the Science ones by text substitution (chapter
  codes, the Kannada term glossary, subject wording, the example sub-topic in the structure brief).
* `mkenv2.py` generated the chapter builders (`build3vc.py`, `build3ve.py`) and the two whole-book finishers
  (`finish_vc.py`, `finish_ve.py`). The Kannada finisher was patched so that the tag `Model` is counted under
  "Model questions" in the exams table (the Science Kannada finisher only recognised the Kannada word).
* No numerical removal was done for this subject, so `NUMDROP` is not used and `mk_enin.py` filters nothing.
* Repeat judging: only 28 candidate pairs existed after the automatic merge, so the dedicated judging agents were
  skipped; the structure agents (which also report leftover repeats) removed 73 more repeats and marked 168 as "see".

## Stage results
| Stage | Result |
|---|---|
| Parse | 1,611 records |
| Auto repeat merge | 38 merged, 1 unusable record, 1,572 classified |
| Classification | 8 agents, 220 lines each; 2 items rejected as not environment |
| Structure | 9 agents (one per chapter): sub-topics, repeats, moves; 7 more questions moved out as not environment |
| Authoring (Kannada) | 71 input files, 36 agent jobs; 1,490 entries requested, **36 dropped**, 1,454 written |
| Translation (English) | 71 files, 27 agent jobs; independent check: 71 of 71 files pass |
| Books | Kannada 176 pages; English 172 pages |

Authoring dropped entries the agent could not answer reliably: garbled or truncated options (mostly match-the-list
questions whose option lines were lost in the PDF), stems merged from two questions, or questions with no or several
defensible answers. Each is recorded in the agent's flags file.

## Things worth knowing
* A question moved to another chapter by the structure agent is not added to the destination automatically. One
  move (V06 to V07) was applied by hand by editing `dedup_V07.json` and `st/out_V07.txt` before authoring.
* `conv.py` requires a space after the `|` in an entry header. Agents sometimes wrote `=== GID |` with empty tags for the
  untagged PW questions; 17 such headers were rewritten to `=== GID | Model` (otherwise 9 questions of V06 silently
  disappeared from the chapter).
* `mk_enin.py` contains an absolute working-directory path; adapt it when copying it to a new subject.
* Answer keys: agents corrected the printed key on 38 questions, dropped 36 and added about 195 notes on questions that are arguable or
  dependent on a date. The full list is `data/environment/author-flags.txt` (one section per authoring file:
  `GID | printed x | correct y | reason`, `GID | NOTE | reason`, `GID | DROP | reason`). It is a **review list for a
  human**; current facts in this subject (counts of sites, targets, amendments) change with time.
* The English translation notes (typos kept, option text normalised) were reported by the agents but, unlike the
  Science run, were not collected into a ledger file.
