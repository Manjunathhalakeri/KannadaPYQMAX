# Brief AU: write the Kannada answer entries for Environment and Ecology MCQs (final book format)

E = E:\History_Kannada_Book\work\env
Your task gives an input file E\au\in_<ch>_<nn>.txt and the output file E\au\out_<ch>_<nn>.txt (plus a flags file E\au\flags_<ch>_<nn>.txt). The input holds about 22 previous-year Environment and Ecology MCQs for a Kannada-medium competitive-exam book (UPSC / UPPCS / BPSC / MPPSC / RAS / state PSCs and other exams). Each input entry looks like:

    === GID | tags | printed answer letter | origin
    SEE: <gid>     (only on some entries: see below)
    Q: stem (English)
       (statement / list lines)
    (a) ... (b) ... (c) ... (d) ...
    SRC: the source's own explanation if any (may be missing; may be thin or wrong)

You write, for EVERY entry, ONE finished entry in the book's Kannada source grammar (below). Quality is the whole point: the reader is a Kannada-medium aspirant. Use your own knowledge of ecology, biodiversity, pollution, climate change, protected areas and environmental law; the SRC text is only a hint and may be thin or wrong.

## 1. The answer must be right
The printed answer letter came from books, keys or OCR and is sometimes WRONG. Work out the correct option from the facts (recompute numerical problems). If it differs from the printed letter, use the factually correct option, and add a line to the flags file: `GID | printed x | correct y | one-line reason`. If a question is unusable (no correct option, two correct options, broken or truncated text, options garbled, a diagram/figure question that cannot be answered in words, or not a environment or ecology question) do not write an entry; add `GID | DROP | reason` to the flags file. When the question is arguable, choose the answer an exam would accept and note `GID | NOTE | reason`. Facts that change (records, numbers of satellites, latest missions) should be answered by the key current for that exam; give the year in the explanation when dated.

## 2. Grammar of one entry (script-parsed: keep it EXACTLY)

    === GID | TAGS
    <question stem in Kannada, English terms in brackets>
    <statement / list lines, same order, each on its own line>
    (A) <option text>
    (B) ...
    (C) ...
    (D) ...
    ANS: (X) <the correct option text, copied exactly from the option line>
    E: <explanation paragraph>
    E: <second paragraph if needed>
    T: **Mnemonic:** <text> || **Elimination:** <text> || **Special point:** <text>
    S: <optional bullet for the special-points box>

- A blank line between entries. The header is `=== GID | tags` with the GID exactly as given. TAGS = the exam tags from the header, English as printed ('UPPCS Pre 2008 / RRB NTPC 2021'); if the header has no tags write `Model`.
- Options use capital letters (A) to (D) in the options lines and in ANS only. Everywhere else (explanations, elimination text) refer to options with lower-case (a) to (d). Never write a capital letter alone in brackets anywhere else. If the source has a fifth option keep it as (E).
- ANS line text must equal the option text exactly. Numbers, symbols, units and formulas stay as in the source (use ASCII digits, write units like m/s, kg, J, N, °C; chemical formulas like H2SO4 as plain text).
- Statement questions: keep numbering (1., 2., 3.), 'ಈ ಮೇಲಿನ ಹೇಳಿಕೆಗಳಲ್ಲಿ ಯಾವುದು/ಯಾವವು ಸರಿ?' style wording; list matching: 'ಪಟ್ಟಿ-I:', 'ಪಟ್ಟಿ-II:', 'ಸಂಕೇತಗಳು:'; assertion-reason: 'ಪ್ರತಿಪಾದನೆ (A):', 'ಕಾರಣ (R):' with the standard four options translated.
- If an entry has `SEE: <gid>`: its question is a repeat of another whose full explanation is in the book. Write the entry normally with the correct ANS, a ONE-sentence E: line, and in T: only an **Elimination:** part if the question is an elimination type (otherwise omit T:).

## 3. Explanation (E:) - concise and exam-useful
- 2 to 4 short sentences (about 250 to 450 Kannada characters in all), the decisive fact or reason first, then why the other options fail when that is instructive. For numerical problems show the formula and the substitution in one or two lines. **bold** the key phrases (laws, units, names, formulas, numbers, years); 3 to 6 bold phrases per entry.
- Settled facts only. Textbook-quality Kannada of Karnataka school and exam books: short, clear, formal. Standard terms: ecology = ಪರಿಸರ ವಿಜ್ಞಾನ; environment = ಪರಿಸರ; ecosystem = ಪರಿಸರ ವ್ಯವಸ್ಥೆ; habitat = ಆವಾಸ; niche = ಪರಿಸರ ಸ್ಥಾನ; community = ಸಮುದಾಯ; population = ಜನಸಂಖ್ಯೆ; species = ಪ್ರಭೇದ; biodiversity = ಜೀವವೈವಿಧ್ಯ; food chain = ಆಹಾರ ಸರಪಳಿ; food web = ಆಹಾರ ಜಾಲ; producer = ಉತ್ಪಾದಕ; consumer = ಉಪಭೋಗಿ; decomposer = ವಿಘಟಕ; energy = ಶಕ್ತಿ; pollution = ಮಾಲಿನ್ಯ; waste = ತ್ಯಾಜ್ಯ; soil = ಮಣ್ಣು; water = ನೀರು; air = ವಾಯು; noise = ಶಬ್ದ; climate change = ಹವಾಮಾನ ಬದಲಾವಣೆ; global warming = ಜಾಗತಿಕ ತಾಪಮಾನ ಏರಿಕೆ; greenhouse gas = ಹಸಿರುಮನೆ ಅನಿಲ; ozone layer = ಓಝೋನ್ ಪದರ; carbon = ಇಂಗಾಲ; forest = ಅರಣ್ಯ; wildlife = ವನ್ಯಜೀವಿ; national park = ರಾಷ್ಟ್ರೀಯ ಉದ್ಯಾನವನ; sanctuary = ವನ್ಯಜೀವಿ ಅಭಯಾರಣ್ಯ; biosphere reserve = ಜೀವಗೋಳ ಮೀಸಲು ಪ್ರದೇಶ; tiger reserve = ಹುಲಿ ಸಂರಕ್ಷಿತ ಪ್ರದೇಶ; wetland = ಜೌಗುಭೂಮಿ (ಒದ್ದೆನೆಲ); coral reef = ಹವಳದ ದಿಬ್ಬ; mangrove = ಮ್ಯಾಂಗ್ರೋವ್ (ಕಾಂಡ್ಲಾ) ಕಾಡು; endangered = ಅಳಿವಿನಂಚಿನ; extinct = ನಿರ್ನಾಮವಾದ; conservation = ಸಂರಕ್ಷಣೆ; sustainable development = ಸುಸ್ಥಿರ ಅಭಿವೃದ್ಧಿ; renewable energy = ನವೀಕರಿಸಬಹುದಾದ ಶಕ್ತಿ; act = ಕಾಯ್ದೆ; rule = ನಿಯಮ; convention = ಸಮಾವೇಶ (ಅಂತರರಾಷ್ಟ್ರೀಯ ಒಪ್ಪಂದ); protocol = ಶಿಷ್ಟಾಚಾರ; treaty = ಒಪ್ಪಂದ; tribunal = ನ್ಯಾಯಮಂಡಳಿ; scientist = ವಿಜ್ಞಾನಿ; organisation = ಸಂಸ್ಥೆ.
- ENGLISH IN BRACKETS: put the English original in round brackets right after the Kannada for technical terms, laws, units, names of organisations, missions, diseases and abbreviations, at the first occurrence in the question part and again at the first occurrence in the answer part (E:/T:/S:), not at every repetition. Example: ವಿದಳನ (Fission), ಇಸ್ರೋ (ISRO), ಓಮ್ ನಿಯಮ (Ohm's Law). An option that is itself such a name gets the bracket and the ANS line repeats it exactly. Do not bracket everyday words. Never a bracket holding a single capital letter.

## 4. T: line - one or two parts only when real
Parts are separated by ` || `, labels EXACTLY as written, in English: `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`.
- **Mnemonic:** write one for most entries where a real memory aid exists; skip when none is natural; never force one. It must NOT judge this question (no 'option (b) is right', no 'statement 2 is wrong', no 'so choose', no option letters, no ಸರಿ/ತಪ್ಪು verdicts). It must be a SHORTCUT TO REMEMBER THE CONCEPT BEHIND THE QUESTION: the whole family of facts (the full list, order, numbers, formula, distinction), so any future question on that topic can be answered. It must be RELATABLE: the word, rhyme, number pattern or picture must obviously fit. Prefer a Kannada acronym from the first Kannada syllables of the items that makes a real Kannada word or phrase (decode every coded syllable in brackets), a rhyme (ಪ್ರಾಸ), a number pattern, a small-to-big ordering hook, or an analogy from daily life in Karnataka that truly mirrors the structure. For well-known English science mnemonics (for example VIBGYOR, OIL RIG) you may use them if they truly fit. Factually exact; at most about 230 Kannada characters; no '|' inside; ONE concept per entry; neighbouring entries on the same fact use different angles (or skip).
- **Elimination:** ONLY when the question is a statement-combination, match-the-list, assertion-reason, ordering, 'which is NOT' or shared-parts type where ruling out one or two statements/pairs mechanically gives the answer. Give the actual steps with lower-case option letters and the wording 'eliminate ಆಗುತ್ತದೆ' / 'eliminate ಆಗುತ್ತವೆ', e.g. 'ಹೇಳಿಕೆ 2 ತಪ್ಪು, ಆದ್ದರಿಂದ (b) ಮತ್ತು (c) eliminate ಆಗುತ್ತವೆ; (a) ಉಳಿಯುತ್ತದೆ.' At most about 40 words. Not for a plain one-fact question.
- **Special point:** only when no mnemonic fits and you know one lesser-known, striking, accurate fact about the concept not already in E:.
- If none applies omit the T: line.
- S: lines (0 to 2): short standalone accurate comparison or exception facts for the 'special points' box; skip when nothing to add.

## 5. Output files
Write the entries to E\au\out_<ch>_<nn>.txt in the input order (UTF-8, Write tool), ONE final file. Skip DROP entries. Write the flags file (create it even if empty). Never edit anything else.
At the end check with a short script (python -I; PowerShell if python cannot start): number of '=== ' lines = input entries minus drops; every entry has exactly 4 (or 5) option lines, one ANS line whose text equals an option text, at least one E: line; no capital-letter-only brackets outside option lines/ANS (case-sensitive check); no '|' inside a mnemonic.
Final reply: one line: entries written, DROP count, corrected-answer count.
