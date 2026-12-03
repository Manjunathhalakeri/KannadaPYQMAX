# 03 · Rules and conventions

These are the rules that were set for the AI agents and for the scripts. The authoritative wording is in the
briefs (`briefs/<subject>/brief_*.md`); this page collects and explains them.

## A. Rules for the authoring agent (`brief_au.md`)

### A1. The answer must be right
* The printed answer letter came from books, answer keys or OCR and is **sometimes wrong**. The agent works out the
  correct option from the facts (and recomputes numerical problems). If it differs from the printed letter it uses
  the factually correct option and records `GID | printed x | correct y | one-line reason` in the flags file.
* A question that is unusable (no correct option, two correct options, broken or truncated text, garbled options, a
  diagram question that cannot be answered in words, or not a science question) is **not written**; the agent records
  `GID | DROP | reason`.
* When a question is arguable, choose the answer an exam would accept and record `GID | NOTE | reason`.
* Facts that change (records, number of satellites, latest missions) follow the key current for that exam and the
  explanation states the year.

### A2. Entry grammar (script-parsed; keep it exactly)
```
=== GID | TAGS
<question stem>
<statement / list lines, one per line, same order>
(A) option
(B) option
(C) option
(D) option           (a fifth option is (E))
ANS: (X) <text copied exactly from the option line>
E: <explanation paragraph>
E: <second paragraph if needed>
T: **Mnemonic:** ... || **Elimination:** ... || **Special point:** ...
S: <optional bullet for the special-points box>
```
* One blank line between entries; the header GID is exactly as given; TAGS are the exam tags as printed
  (for example `UPPCS Pre 2008 / RRB NTPC 2021`); when there are no tags write `Model`.
* Options use **capital** letters `(A)` to `(D)` in the option lines and in `ANS:` **only**. Everywhere else
  (explanations, elimination text) options are referred to in lower case `(a)` to `(d)`. A lone capital letter in
  brackets anywhere else is a defect (exceptions: `Assertion (A):` and `Reason (R):`).
* The `ANS:` text must equal the option text character for character.
* Numbers, symbols, units and formulas stay as in the source (ASCII digits; units like `m/s`, `kg`, `J`, `N`, `°C`;
  chemical formulas as plain text like `H2SO4`).
* Statement questions keep their numbering `1.`, `2.`, `3.`; list-matching uses `List-I:`, `List-II:`, `Codes:`;
  assertion-reason uses `Assertion (A):` and `Reason (R):` with the four standard options translated.
* An entry with `SEE: <gid>` is a repeat whose full explanation is in the book: it gets the correct `ANS`, a
  **one-sentence** `E:` line, and an **Elimination** part only if it is an elimination-type question.

### A3. Explanation (`E:`)
* 2 to 4 short sentences (about 250 to 450 Kannada characters), decisive fact or reason first, then why the other
  options fail when that is instructive. Numerical problems show the formula and the substitution in one or two lines.
* **Bold** the key phrases (laws, units, names, formulas, numbers, years): 3 to 6 bold phrases per entry.
* Settled facts only. Textbook-quality Kannada of Karnataka school and exam books: short, clear, formal; a fixed
  glossary of standard terms is given in the brief (force = ಬಲ, velocity = ವೇಗ, and so on).
* **English in brackets.** Technical terms, laws, units, organisation and mission names, diseases and abbreviations
  get the English original in round brackets at the first occurrence in the question part and again at the first
  occurrence in the answer part. Everyday words get no bracket. Never a bracket holding a single capital letter.

### A4. The `T:` line (mnemonic, elimination, special point)
* Parts are separated by ` || `, labels exactly `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`.
* **Mnemonic**: a shortcut to remember the *concept behind the question* (the whole family of facts), so any future
  question on that topic can be answered. It must **not** judge this question (no "option (b) is right", no
  "so choose"), must not contain option letters, must be factually exact, relatable (acronym that is a real word,
  rhyme, number pattern, small-to-big hook, or an everyday analogy), at most about 230 Kannada characters, no `|`,
  one concept per entry; neighbouring entries on the same fact use different angles (or skip). Well-known English
  science mnemonics (VIBGYOR, OIL RIG) may be used when they truly fit. Skip when none is natural – never force one.
* **Elimination**: only for statement-combination, match-the-list, assertion-reason, ordering, "which is NOT" or
  shared-parts questions where ruling out one or two statements mechanically gives the answer. Real steps, lower-case
  letters, and the wording "eliminate ಆಗುತ್ತದೆ", at most about 40 words.
* **Special point**: only when no mnemonic fits and the agent knows one lesser-known, striking, accurate fact not
  already in `E:`.
* If none applies, omit the `T:` line.

### A5. Output discipline
Write the entries in input order to one final UTF-8 file, skip DROP entries, write the flags file (even if empty),
never edit anything else, then run a short self-check: entry count = input entries minus drops; 4 or 5 options per
entry; exactly one `ANS` whose text equals an option; at least one `E:`; no capital-only brackets outside option
lines/ANS; no `|` inside a mnemonic.

## B. Rules for repeats (`brief_dd.md`, `brief_st.md`)

| Verdict | Meaning | Effect in the book |
|---|---|---|
| `REMOVE` | Same question, same answer content, minimal change (wording, option order, other exam tag) | later question deleted, its exam tags merged into the earlier one |
| `SEE` | Same fact tested in a different form (other options, NOT-version, assertion-reason vs plain) | later question stays, explanation becomes "see Q n" |
| KEEP | Different question, or only loosely related | nothing |

* Be strict: a different scheme, committee, year, number, institution or exception means **KEEP**.
* Unsure SEE vs KEEP → KEEP. Unsure REMOVE vs SEE → SEE.
* The earlier question (smaller id) is the one kept in full; the later id is written first on the line.
* Never two lines for the same later id; never point at a question that is itself removed (follow the chain).

## C. Rules for classification (`brief_cls.md`)
Judge by the fact tested. See the chapter table in [02-pipeline-stages.md](02-pipeline-stages.md). Non-science items
get `X` only when clearly non-science; otherwise the nearest chapter or S16.

## D. Numbering rules
* Question numbers are **chapter-local and sequential**, computed after repeat removal.
* A repeat shown as `SEE` is rendered as "see Q n" using the *printed* number of the kept question.
* Omitted questions (numerical removal) are omitted **without renumbering** – see
  [05-numerical-removal.md](05-numerical-removal.md).
* A section heading left with no question after omission is dropped.

## E. Page and layout conventions
* Three-column pages, 197.6 mm × 279.4 mm, answer and explanation directly under each question (`INLINE=1`).
* Coloured question and answer blocks, red highlight for the key words, a purple "Special points" box.
* After every chapter a full-page author photo page. Free space at the bottom of columns is filled with the photo,
  sized to the space (`postc.py`).
* Diagonal watermark, top-right header with a link, footer with a link, the book name and the continuous page number.
* The whole-book front page has the chapter index (chapter, name, question count, start page) and an "exams covered"
  table grouped by exam family (UPSC, SSC, RRB, Karnataka exams, other state PSCs, model questions).

## F. Quality rules that apply to every stage
* **Accuracy and preservation come first.** Do not rewrite or paraphrase source text unless the stage requires it.
* **Do not trust an agent's self-report.** Always re-run the independent checker (`check_en.py`, `assemble_*`) over
  every output. Several agents reported "no problems" from checks that were case-insensitive or incomplete.
* **Keep a ledger.** Every place where the source was garbled, misspelled or inconsistent and an agent chose a
  reading is written to `data/science/english-translation-issues.txt` so a human can review it.
* **The original is never modified.** Edited editions are always saved as separate files.
