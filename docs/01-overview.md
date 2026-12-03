# 01 · Overview

## Goal

Produce, for each subject, a **chapter-wise PYQ book** that a Kannada-medium (and, separately, an
English-medium) aspirant can study from. For every question the book shows:

1. the question exactly as asked, with its exam tags (for example `RRB Group D 2022 Shift 1`),
2. the **correct answer**, verified by the author agent (printed keys in the sources are sometimes wrong),
3. a short **explanation** (2 to 4 sentences, decisive fact first),
4. a **mnemonic** — a memory aid for the *concept* behind the question, never a verdict on the question,
5. an **elimination** line for statement-combination, matching, assertion-reason and "which is NOT" types,
6. optional **special points** (extra, accurate comparison or exception facts).

Questions that repeat across exams are shown once with all their exam tags merged; near repeats point to the
earlier explanation ("see Q n"). Every chapter ends with a full-page author photo page; the whole book has a
front index, an exam table, a diagonal watermark, a running header and a footer with page numbers.

## Architecture in one picture

```
 raw sources (PDF scans -> text)            [not in repo]
        |
        v
 1  PARSE        parse_*.py              ->  raw_*.jsonl        (one record per question)
        |
        v
 2  UNIFY        unify.py                ->  unified.jsonl      (ids G00001..., auto-merge of exact repeats,
                                             cand_pairs.jsonl    candidate repeat pairs)
        |
        v
 3  CLASSIFY     mkcls.py + agents (CLS) ->  cls_map.json       (question -> chapter S01..S16)
        |
        v
 4  DEDUP        prep_ch.py + agents (DD)->  dedup/dd_*.txt     (REMOVE / SEE decisions)
        |
        v
 5  STRUCTURE    mkst.py + agents (ST)   ->  st/out_*.txt       (sub-topics, moves, more repeats)
        |           merge_st.py
        v
 6  AUTHOR       mkau.py + agents (AU)   ->  au/out_*.txt       (the finished Kannada entries)
        |
        v
 7  ASSEMBLE     assemble_ch.py          ->  book/<ch>/src_*.txt, q_*.md, a_*.md, points_*.md
        |
        v
 8  BUILD        build3*.py + build_book*.py + headless Chrome  ->  chapter PDFs (raw)
        |
        v
 9  FINISH       finish_*.py + postc.py  ->  whole-book PDF (index, exam table, watermark, photos)

 English edition:   au/out_*  --agents (EN)-->  au_en/out_*  --assemble_en.py--> book_en/  --> same 8, 9
 Numerical removal: classify Physics/Chemistry -> drop lists -> NUMDROP env var at build time (no renumbering)
```

## Key ideas that make it work

* **Stable ids.** Every question gets an id `Gnnnnn` when the sources are unified. The id travels through every
  stage, so decisions (repeats, removals, translations) are keyed by id and survive reordering.
* **Agents write plain-text files in a strict grammar.** Scripts parse that grammar and refuse bad entries, so
  agent output is always machine-checkable (see [04-file-formats.md](04-file-formats.md)).
* **Work is chunked** into small units (about 22 questions per authoring file, up to 3 files per translation job)
  so a failed or interrupted agent loses little and can be re-run alone.
* **Everything is re-runnable and idempotent.** Schedulers mark claimed jobs with marker files; a job counts as
  done only when its output file exists and passes the checker.
* **Optional behaviour is environment-variable driven** (for example `NUMDROP`, `DEDUP`, `INLINE`, `KEYSUF`), so
  the same builders serve the Kannada edition, the English edition and the numericals-removed edition.
* **Original numbering is sacred.** When questions are omitted (numerical removal), the remaining questions keep
  the numbers they had, so a reader or teacher can cross-refer between editions.

## Science run in numbers

| Item | Count |
|---|---|
| Questions printed in the original Kannada book (after repeat removal) | 14,211 |
| Entry blocks in the authoring output files | 14,218 |
| Chapters | 16 (S01 to S16) |
| Authoring input files | 671 (about 22 questions each) |
| Physics and Chemistry questions screened for numericals | 8,965 |
| Heuristic candidates sent for classification | 3,467 |
| Formula-based numericals removed | 1,143 (Physics 1,036, Chemistry 107) |
| Questions kept in the numericals-removed edition | 13,068 |
| Original Kannada book | 1,412 pages |
| Kannada book, numericals removed | 1,318 pages |
| English book, numericals removed | 1,266 pages |
