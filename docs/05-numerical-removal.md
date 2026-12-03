# 05 · Removing formula-based numerical problems (Physics and Chemistry)

## The request (the rules set by the owner)

* Remove **only** questions that require a numerical calculation using a formula.
  * Physics: speed, velocity, acceleration, force, work, power, energy, electricity (resistance, current, voltage),
    pressure, density and similar.
  * Chemistry: mole concept, molarity, molecular mass, percentage composition, concentration and similar.
* **Keep** all conceptual, theoretical, factual, statement-based, assertion-reason, matching and MCQ questions.
* Do **not** remove a question merely because it contains numbers, units, equations or chemical formulas.
* **Preserve the original question numbers** (no renumbering) and the original layout, fonts, tables and structure.
* Do not modify retained answers or explanations. Delete the answer and explanation of every removed question.
* Remove blank spaces and broken layouts left by the removal.
* Do not rewrite or paraphrase any question. Do not touch Biology or other subjects.
* Keep the original PDF unchanged and save the result as a separate PDF.
* Report: removed Physics count, removed Chemistry count, retained total, and a separate list of removed question numbers.
* **Classify first, then remove.** Accuracy and preservation are the top priority.

## Method

```
 1  fx1.py   heuristic candidates   (a digit in the stem + substitution in the source solution, or a
                                    "calculate/find/how much..." stem + a digit)         -> fx_cand.json 'cand'
 2  fx2.py   WIDER candidate net    (any digit outside years/shift labels, words like doubled/halved/ratio/
                                    percent/how many, or any substitution in the solution)  -> 'wide'
 3  fx3.py   review files           fx/rv_NNN.txt, 90 entries each:  ### id chapter ans=x / question / SOL
 4  agents   classify               brief_fx.md -> fx/lab_NNN.txt   (id | CALC / KEEP / BORDER | why)
 5  fx4.py   merge + integrity      labels.json, checks every ### id has exactly one label, in order
 6  by hand  resolve BORDER         BORDER_CALC list inside fx5.py (11 ids judged as calculations)
 7  fx5.py   drop lists             drop = CALC + resolved BORDER, plus the repeat-closure (below)
 8  build    NUMDROP=<drop file>    build3sf.py (Kannada) / build3se.py (English)
```

### Labels
* `CALC` – solving it **requires** arithmetic with a formula (kinematics, F = ma, W = Fd, P = W/t, Ohm's law,
  series/parallel resistance, specific-heat numericals, lens/mirror formula, v = fλ, mole concept, molarity,
  molecular mass from atomic masses, percentage composition, pH from concentration, gas-law numericals,
  half-life numericals, ratio problems that need a formula to compute a number, ...).
* `KEEP` – everything else, including questions that only *contain* numbers, units or formulas but are answered by
  knowledge ("value of g", "speed of light", "atomic number of Na", "which formula is correct", SI units, dimensions).
* `BORDER` – real doubt (a very light one-step conversion, or recall versus calculation unclear). Prefer KEEP when
  it is really recall.
* The agent decides from what is needed to answer, using the printed answer and the solution text as evidence. It
  never decides from the chapter alone.

### Repeat closure
A question that is a `SEE` repeat of a removed numerical (or the reverse) is removed too, repeatedly until no pair
is split. This keeps "see Q n" pointers valid and removes variants of the same numerical.

### No renumbering (`NUMDROP`)
`build_book_c.py` and `build_book_en.py` read an optional environment variable `NUMDROP` naming a file of ids.
The question **numbers are computed first, over the full list**, and the dropped ids are removed afterwards, so
every remaining question keeps its original number. Section headings left with no question are removed. Answers
that belong to a dropped question are ignored. Without the variable nothing changes.

## Result

| Chapter | Before | Removed |
|---|---|---|
| S01 Measurement and units | 954 | 225 |
| S02 Motion, force, work, fluids | 1,456 | 382 |
| S03 Heat, waves, sound | 535 | 35 |
| S04 Light and optics | 909 | 135 |
| S05 Electricity and magnetism | 981 | 255 |
| S06 Modern physics | 129 | 4 |
| **Physics total** | | **1,036** |
| S07 Matter, atoms, bonding | 1,535 | 67 |
| S08 Reactions, solutions | 1,368 | 33 |
| S09 Metals, carbon, fuels | 1,098 | 7 |
| **Chemistry total** | | **107** |
| **All removed** | | **1,143** |

Physics and Chemistry screened: 8,965 questions; kept 7,822. Whole book: 14,211 questions before and
**13,068 kept**. (The authoring output files contain 14,218 entry blocks; the 7-entry difference to the printed
count was not investigated and does not affect the removal, which is keyed by id.) Biology and the other chapters
(S10 to S16) were not touched.

The per-chapter list of removed **original question numbers** is
`data/science/Removed_Numerical_Questions_List.txt`; the ids are in `data/science/numerical-removal/drop_S0x.txt`.

## Verification that was done and what was not
* Done: every kept question number is present in every rebuilt chapter; removed numbers appear only as list items
  inside other questions' statements.
* Not done: the classification labels were produced by agents and spot-checked, not re-read one by one by a human.
  Borderline cases (11 calculations, the rest kept) were resolved by hand.
