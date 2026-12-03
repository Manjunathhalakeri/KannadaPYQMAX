# 09 · Runbook: producing a new subject (or a new edition)

Assume subject code `X` (for example Science = `S`), working folder `work\<subject>\`.

## 0. Prepare
1. Extract each source PDF to text (`txt_*.txt`, with `=====PAGE n=====` markers if the parser expects them).
2. Copy the briefs from `briefs/science/` and adapt the wording: chapter list in `chapters.txt`
   (`code | Kannada title (English title) | scope`), subject name in each brief, glossary of Kannada terms.

## 1. Questions → records → chapters
1. Write or adapt a parser (`parse_*.py`) per source layout → `raw_*.jsonl`.
2. `python unify.py` → `unified.jsonl`, `dedup_auto.json`, `cand_pairs.jsonl`.
3. `python mkcls.py` → `cls/in_NN.txt`; launch classification agents (`brief_cls.md`); merge their outputs into
   `cls_map.json` (`{gid: code}`) together with `pre_map.json`.
4. For each chapter: `python prep_ch.py <ch>` → launch repeat-judging agents (`brief_dd.md`) → `python mkst.py <ch>` →
   launch the structure agent(s) (`brief_st.md`) → `python merge_st.py <ch>` (if chunked).

## 2. Author
1. `python mkau.py <ch>` for every chapter → `au/in_<ch>_NN.txt`.
2. `python next_au.py 20` → launch one agent per job line with the author brief.
3. Validate and assemble: `python assemble_ch.py <ch>`; read the report line (`entries kept N of M | problems [...]`).
   Re-run any file whose entries are rejected.

## 3. Build the Kannada edition
`python build3<x>.py <ch>` for every chapter (sequentially), then `finish_<x>.py book <out.pdf>`.

## 4. English edition
Follow [06-english-edition.md](06-english-edition.md): filter inputs, translate, `check_en.py`, `check_en.py merge`,
`assemble_en.py`, `build3se.py`-style builder, finisher.

## 5. Optional edits
* **Omit a class of questions** (like numericals): produce a classification by agents, resolve borderline cases by
  hand, write one id list per chapter, build with `NUMDROP`. Never renumber. See
  [05-numerical-removal.md](05-numerical-removal.md).
* **Different exam subset or language:** drive it by the tags and the `lang` field; the builders do not care.

## 6. Final checks
* All chapters: kept = authored − dropped − removed repeats; question counts equal across editions.
* Front-page index total equals the sum of chapters; page numbers are continuous; bookmarks = chapters + 1.
* Spot-render the index page and two pages from different chapters; read them.
* Keep the original PDF untouched; write edited editions to new file names.
