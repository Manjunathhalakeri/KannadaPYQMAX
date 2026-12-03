# 04 · File formats and identifiers

## Identifiers
* **Question id** `Gnnnnn` (for example `G08235`): assigned in `unify.py` in a fixed file order; never changes.
* **Chapter code** `Sxx` (Science), `Gxx`/`Hxx`/`Exx` in other subjects' own pipelines.
* **Authoring file** `Sxx_nn` (two-digit file number inside a chapter): about 22 questions, in sub-topic order.

## Records (`raw_*.jsonl`, `unified.jsonl`)
One JSON object per line:

| Field | Meaning |
|---|---|
| `gid` | question id (added by `unify.py`) |
| `src` | source family (`pyq`, `pw`, `k21`, `dish`, `rly`, ...) |
| `file` | source file name |
| `subj` | source's own subject label (only some sources) |
| `stem` | question text |
| `opts` | list of option strings (up to five) |
| `ans` | printed answer letter, lower-case, or `?` |
| `tags` | exam tags, joined with `; ` |
| `expl` | the source's own explanation (hint only) |
| `lang`, `orig` | `orig` keeps the original language; `lang` is set to `en` |
| `bad` | true if the stem is empty or fewer than two options |

## Authoring input (`au/in_Sxx_NN.txt`)
```
=== G11014 | RPF Constable 2024 02 Mar, 2025 Shift 3 | b | en
SEE: G09999                      (only if this is a repeat to be explained by reference)
Q: stem text
   (a) ...  (b) ...  (c) ...  (d) ...
SRC: the source's own explanation, trimmed to 520 characters
CHK: optional automated hint
```
Header fields: `gid | tags | printed answer | original language`.

## Authoring output (`au/out_Sxx_NN.txt`)
The entry grammar in [03-rules-and-conventions.md](03-rules-and-conventions.md#a2-entry-grammar-script-parsed-keep-it-exactly).
The Kannada text uses Kannada script with the English original in brackets for technical terms.

## Flags (`au/flags_Sxx_NN.txt`)
```
GID | printed x | correct y | reason       answer corrected
GID | DROP | reason                          question unusable
GID | NOTE | reason                          arguable question
```

## Decisions
```
dedup/dd_<ch>_<nn>.txt        REMOVE | later | earlier | reason   /   SEE | later | earlier | reason
st/out_<ch>.txt              TOPIC | n | Kannada title | English title
                             REMOVE | later | kept | reason
                             SEE | gid | kept | reason
                             MOVE | gid | Syy | reason
                             SUB | gid | n
cls/out_<nn>.txt             gid | Sxx          (or gid | X)
```

## Chapter folder (`book/Sxx/`, English: `book_en/Sxx/`)
| File | Content |
|---|---|
| `src_Sxx.txt` | all kept entries in book order with `### n.m Sub-topic` headings |
| `dd.txt` | `SEE | later | earlier | repeat` lines for this chapter |
| `meta.txt` | `title=`, `sub=`, `doctitle=` used by the HTML builder |
| `q_Sxx.md` | questions: `**Q{{GID}}.** stem **[tags]**` followed by option lines |
| `a_Sxx.md` | answers: `**Q{{GID}}. Correct Answer: (X) text**` + core concept + elimination/logic trick |
| `points_Sxx.md` | special-points boxes |
| `extras_tb.md` | tables or mind maps (empty for Science) |

The `Q{{GID}}` placeholder is resolved to a printed number by the builder, which also resolves "see Q n" references.

## Build outputs
* `chSxx_<suffix>_3.html`, `chSxx_<suffix>_3.pdf` – built HTML and its Chrome print.
* `chSxx_<suffix>_raw3.pdf` – the PDF saved through `pymupdf` (input to the finishing step).
* `chSxx_<suffix>_meta.json` – `{title, n, see, removed, tags[]}`; `n` is the number of questions printed, `tags` the exam
  tags used for the "exams covered" table.
* Suffixes: `sc` Kannada, `sf` Kannada numericals-removed, `se` English numericals-removed (and `ec`, `en`, `ge`, ... for
  other subjects).

## Numerical-removal files (`data/science/numerical-removal/`)
| File | Content |
|---|---|
| `drop_S01.txt` ... `drop_S09.txt` | one question id per line to omit from that chapter |
| `labels.json` | `{id: [label, reason]}` for every screened question (`CALC`, `KEEP`, `BORDER`) |
| `border.txt` | the borderline ids that were resolved by hand |
| `report.json` | per chapter: questions before, removed count, original numbers, ids |
| `../Removed_Numerical_Questions_List.txt` | per-chapter list of the removed questions' original numbers |
