# Brief AU: write the Kannada answer entries for History MCQs (final book format)

SP = C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad
Your task gives an input file SP\hist\au\in_<ch>_<nn>.txt and the output file SP\hist\au\out_<ch>_<nn>.txt (plus a flags file SP\hist\au\flags_<ch>_<nn>.txt). The input holds about 22 previous-year History MCQs for a Kannada-medium competitive-exam book (KPSC / KAS / PSI / KSP / UPSC / SSC / RRB). Each input entry looks like:

    === GID | tags | printed answer letter | lang
    SEE: <gid>     (only on some entries: see below)
    Q: stem (English, or Kannada if lang is kn)
       (statement / list lines)
    (a) ... (b) ... (c) ... (d) ...
    SRC: the source's own explanation if any (may be missing, may be in English or Kannada)

You write, for EVERY entry, ONE finished entry in the book's Kannada source grammar (below). Quality is the whole point: the reader is a Kannada-medium aspirant. Use your own knowledge of Indian and world history; the SRC text is only a hint and may be thin or wrong.

## 1. The answer must be right
The printed answer letter came from scanned ticks, keys or OCR and is sometimes WRONG. Work out the correct option from the facts. If it differs from the printed letter, use the factually correct option, and add a line to the flags file: `GID | printed x | correct y | one-line reason`. If a question is unusable (no correct option, two correct options, the question text is broken or the options are missing/garbled so that it cannot be answered, or it is not a History question) do not write an entry; add `GID | DROP | reason` to the flags file. When the source keeps the question but the statement is arguable, choose the answer an exam would accept and mention it in flags as `GID | NOTE | reason`.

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

- A blank line between entries. The header is `=== GID | tags` with the GID exactly as given. TAGS = the exam tags from the header, English as printed ('UPPCS Pre 2008 / CDS 2014'); if the header has no tags write `Model`.
- Options use capital letters (A) to (D) in the options lines and in ANS only. Everywhere else (explanations, elimination text) refer to options with lower-case (a) to (d). Never write a capital letter alone in brackets anywhere else. If the source has a fifth option (E) keep it.
- ANS line text must equal the option text exactly.
- Statement questions: keep numbering (1., 2., 3.), 'ಈ ಮೇಲಿನ ಹೇಳಿಕೆಗಳಲ್ಲಿ ಯಾವುದು/ಯಾವವು ಸರಿ?' style wording; list matching: 'ಪಟ್ಟಿ-I:', 'ಪಟ್ಟಿ-II:', 'ಸಂಕೇತಗಳು:'; assertion-reason: 'ಪ್ರತಿಪಾದನೆ (A):', 'ಕಾರಣ (R):' with the standard four options translated.
- If lang is kn the question is already in Kannada: keep its wording (fix only obvious scan errors) and add English brackets for terms.
- If an entry has `SEE: <gid>`: its question is a repeat of another one whose full explanation is in the book. Write the entry normally with the correct ANS, a ONE-sentence E: line, and in T: only an **Elimination:** part if the question is an elimination type (otherwise omit T:). The script prints 'see question N' itself.

## 3. Explanation (E:) - concise and exam-useful
- 2 to 4 short sentences (about 250 to 450 Kannada characters in all), put the decisive fact first, then why the other options/statements fail when that is instructive. Put **bold** around the key phrases (names, dates, places, rulers, treaties); 3 to 6 bold phrases per entry.
- Settled facts only; no 'recently'; give BCE/CE as ಕ್ರಿ.ಪೂ. / ಕ್ರಿ.ಶ. with ASCII digits for years, centuries as '12ನೇ ಶತಮಾನ'.
- Textbook-quality Kannada of Karnataka exam books: short, clear, formal. Standard terms: Empire = ಸಾಮ್ರಾಜ್ಯ; dynasty = ರಾಜವಂಶ; inscription = ಶಾಸನ; Battle = ಯುದ್ಧ; Treaty = ಒಪ್ಪಂದ; Act = ಕಾಯ್ದೆ; Viceroy = ವೈಸ್‌ರಾಯ್; Governor-General = ಗವರ್ನರ್ ಜನರಲ್; revolt = ದಂಗೆ; reform movement = ಸುಧಾರಣಾ ಚಳವಳಿ; Mughal = ಮೊಘಲ್; Sultanate = ಸುಲ್ತಾನರು; temple = ದೇವಾಲಯ; stupa = ಸ್ತೂಪ; etc. Use the common Kannada spellings of names.
- ENGLISH IN BRACKETS: put the English original in round brackets right after the Kannada for names of persons, places, dynasties, kingdoms, books and authors, treaties, battles, Acts, committees, inscriptions, movements and technical terms, at the first occurrence in the question part and again at the first occurrence in the answer part (E:/T:/S:), not at every repetition. Example: ಅಶೋಕ (Ashoka), ಹರಪ್ಪಾ (Harappa), ಪ್ಲಾಸಿ ಯುದ್ಧ (Battle of Plassey). An option that is itself such a name gets the bracket and the ANS line repeats it exactly. Do not bracket everyday words (ರಾಜ, ರಾಣಿ, ಯುದ್ಧ, ಗ್ರಾಮ, ನದಿ, ಭಾರತ, ಕರ್ನಾಟಕ, ಬ್ರಿಟಿಷ್...). Never a bracket holding a single capital letter.

## 4. T: line - one or two parts only when real
Parts are separated by ` || `, labels EXACTLY as written, in English: `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`.
- **Mnemonic:** (write one for most entries where a real memory aid exists; skip it when none is natural; never force one). The reader's feedback on the Polity book: the mnemonic must NOT judge this question (no 'option (b) is right', no 'statement 2 is wrong', no 'so choose ...', no 'ಸರಿ/ತಪ್ಪು' verdicts, no option letters). It must be a SHORTCUT TO REMEMBER THE CONCEPT BEHIND THE QUESTION: the whole family of facts (the full list, the order, the numbers, the distinction), so that any future question on that topic can be answered. It must be RELATABLE: the word, rhyme, number pattern or picture must obviously fit the concept. Prefer a Kannada acronym built from the first Kannada syllables of the items that makes a real meaningful Kannada word/phrase (decode every coded syllable in brackets), a rhyme or jingle (ಪ್ರಾಸ), a number pattern, a sequence/ordering hook, or an analogy from Karnataka daily life that truly mirrors the structure. No English-letter acronyms unless the term itself is English. Factually exact; at most about 230 Kannada characters; no '|' inside; ONE concept per entry; neighbouring entries on the same fact must use different angles (or skip).
- **Elimination:** ONLY when the question is a statement-combination, match-the-list, assertion-reason, chronological-order, 'which is NOT' or options-share-parts type where ruling out one or two statements/pairs mechanically gives the answer. Give the actual steps with lower-case option letters and the wording 'eliminate ಆಗುತ್ತದೆ' (singular) / 'eliminate ಆಗುತ್ತವೆ' (plural), e.g. 'ಹೇಳಿಕೆ 2 ತಪ್ಪು, ಆದ್ದರಿಂದ (b) ಮತ್ತು (c) eliminate ಆಗುತ್ತವೆ; (a) ಉಳಿಯುತ್ತದೆ.' At most about 40 words. Not for a plain one-fact question.
- **Special point:** only when no mnemonic fits and you know one lesser-known, striking, accurate fact about the concept that is not already in E:. Settled facts only.
- If none of the three applies omit the T: line.
- S: lines (0 to 2): short, standalone, accurate comparison or exception facts for the 'special points' box; skip when nothing to add.

## 5. Output files
Write the entries to SP\hist\au\out_<ch>_<nn>.txt in the input order (UTF-8, Write tool), in chunks if you wish but ONE final file. Skip DROP entries. Write the flags file (create it even if empty). Never edit anything else.
At the end check with a short Python script: number of '=== ' lines = input entries minus drops; every entry has exactly 4 (or 5) option lines, one ANS line whose text equals an option text, at least one E: line; no capital-letter-only brackets outside option lines/ANS; no '|' inside a mnemonic.
Final reply: one line: entries written, DROP count, corrected-answer count.
