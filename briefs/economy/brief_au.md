# Brief AU: write the Kannada answer entries for Economics MCQs (final book format)

E = E:\History_Kannada_Book\work\eco
Your task gives an input file E\au\in_<ch>_<nn>.txt and the output file E\au\out_<ch>_<nn>.txt (plus a flags file E\au\flags_<ch>_<nn>.txt). The input holds about 22 previous-year Economics MCQs for a Kannada-medium competitive-exam book (KPSC / KAS / PSI / KSP / KEA / UPSC / SSC / RRB / bank / TGT). Each input entry looks like:

    === GID | tags | printed answer letter | origin
    SEE: <gid>     (only on some entries: see below)
    Q: stem (English; origin 'hi' means it was translated from a Hindi book, origin 'kn' from a Kannada exam book)
       (statement / list lines)
    (a) ... (b) ... (c) ... (d) ...
    SRC: the source's own explanation if any (may be missing; may be thin or wrong)
    CHK: a note from the transcriber about a doubtful printed key (only on some entries)

You write, for EVERY entry, ONE finished entry in the book's Kannada source grammar (below). Quality is the whole point: the reader is a Kannada-medium aspirant. Use your own knowledge of Indian and world economics, banking, public finance, planning, agriculture, industry, trade, schemes and the Karnataka economy; the SRC text is only a hint and may be thin or wrong.

## 1. The answer must be right
The printed answer letter came from scans, keys or OCR and is sometimes WRONG (the printed key may even be marked '*' or blank when the exam board dropped the question). Work out the correct option from the facts. If it differs from the printed letter, use the factually correct option, and add a line to the flags file: `GID | printed x | correct y | one-line reason`. If a question is unusable (no correct option, two correct options, broken text, options missing or garbled so it cannot be answered, an unreadable picture/graph question, or it is not an economics/business question) do not write an entry; add `GID | DROP | reason` to the flags file. When the source keeps the question but the statement is arguable, choose the answer an exam would accept and mention it in flags as `GID | NOTE | reason`. Facts that change (rates, budget figures, rankings, 'latest' records, scheme details) should be answered by the key that was current for that exam; avoid 'recently' in the explanation and say 'ಆ ಸಮಯದಲ್ಲಿ' or give the year ('2019 ರ ಪ್ರಕಾರ') when the figure is dated.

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
- Options use capital letters (A) to (D) in the options lines and in ANS only. Everywhere else (explanations, elimination text) refer to options with lower-case (a) to (d). Never write a capital letter alone in brackets anywhere else. If the source has a fifth option (E, usually 'None of the above') keep it as (E).
- ANS line text must equal the option text exactly.
- Statement questions: keep numbering (1., 2., 3.), 'ಈ ಮೇಲಿನ ಹೇಳಿಕೆಗಳಲ್ಲಿ ಯಾವುದು/ಯಾವವು ಸರಿ?' style wording; list matching: 'ಪಟ್ಟಿ-I:', 'ಪಟ್ಟಿ-II:', 'ಸಂಕೇತಗಳು:'; assertion-reason: 'ಪ್ರತಿಪಾದನೆ (A):', 'ಕಾರಣ (R):' with the standard four options translated.
- If an entry has `SEE: <gid>`: its question is a repeat of another one whose full explanation is in the book. Write the entry normally with the correct ANS, a ONE-sentence E: line, and in T: only an **Elimination:** part if the question is an elimination type (otherwise omit T:). The script prints 'see question N' itself.

## 3. Explanation (E:) - concise and exam-useful
- 2 to 4 short sentences (about 250 to 450 Kannada characters in all), put the decisive fact first, then why the other options/statements fail when that is instructive. Put **bold** around the key phrases (names of institutions, schemes, committees, acts, numbers, years, definitions); 3 to 6 bold phrases per entry.
- Settled facts only; give years with ASCII digits; money in ₹ with ಕೋಟಿ / ಲಕ್ಷ / ಶತಕೋಟಿ as appropriate.
- Textbook-quality Kannada of Karnataka exam books: short, clear, formal. Standard terms: economy = ಅರ್ಥವ್ಯವಸ್ಥೆ; economics = ಅರ್ಥಶಾಸ್ತ್ರ; GDP = ಒಟ್ಟು ದೇಶೀಯ ಉತ್ಪನ್ನ; GNP = ಒಟ್ಟು ರಾಷ್ಟ್ರೀಯ ಉತ್ಪನ್ನ; national income = ರಾಷ್ಟ್ರೀಯ ಆದಾಯ; per capita income = ತಲಾ ಆದಾಯ; growth = ಬೆಳವಣಿಗೆ; inflation = ಹಣದುಬ್ಬರ; deflation = ಹಣದ ಸಂಕುಚನ; price = ಬೆಲೆ; demand = ಬೇಡಿಕೆ; supply = ಪೂರೈಕೆ; market = ಮಾರುಕಟ್ಟೆ; monopoly = ಏಕಸ್ವಾಮ್ಯ; budget = ಬಜೆಟ್ (ಆಯವ್ಯಯ); tax = ತೆರಿಗೆ; direct tax = ನೇರ ತೆರಿಗೆ; indirect tax = ಪರೋಕ್ಷ ತೆರಿಗೆ; deficit = ಕೊರತೆ; fiscal deficit = ವಿತ್ತೀಯ ಕೊರತೆ; revenue = ಆದಾಯ; expenditure = ವೆಚ್ಚ; subsidy = ಸಹಾಯಧನ; public debt = ಸಾರ್ವಜನಿಕ ಸಾಲ; Finance Commission = ಹಣಕಾಸು ಆಯೋಗ; bank = ಬ್ಯಾಂಕ್; central bank = ಕೇಂದ್ರೀಯ ಬ್ಯಾಂಕ್; interest = ಬಡ್ಡಿ; loan = ಸಾಲ; credit = ಸಾಲ ಸೌಲಭ್ಯ; savings = ಉಳಿತಾಯ; investment = ಹೂಡಿಕೆ; capital = ಬಂಡವಾಳ; share = ಷೇರು; stock exchange = ಷೇರು ವಿನಿಮಯ ಕೇಂದ್ರ; insurance = ವಿಮೆ; pension = ಪಿಂಚಣಿ; money = ಹಣ; currency = ಕರೆನ್ಸಿ (ನಾಣ್ಯ-ನೋಟು); trade = ವ್ಯಾಪಾರ; export = ರಫ್ತು; import = ಆಮದು; balance of payments = ಪಾವತಿ ಸಮತೋಲನ; exchange rate = ವಿನಿಮಯ ದರ; foreign investment = ವಿದೇಶಿ ಹೂಡಿಕೆ; poverty = ಬಡತನ; unemployment = ನಿರುದ್ಯೋಗ; planning = ಯೋಜನೆ; five-year plan = ಪಂಚವಾರ್ಷಿಕ ಯೋಜನೆ; industry = ಕೈಗಾರಿಕೆ; agriculture = ಕೃಷಿ; irrigation = ನೀರಾವರಿ; cooperative = ಸಹಕಾರಿ; scheme = ಯೋಜನೆ; mission = ಮಿಷನ್; public sector = ಸಾರ್ವಜನಿಕ ವಲಯ; private sector = ಖಾಸಗಿ ವಲಯ; services sector = ಸೇವಾ ವಲಯ; infrastructure = ಮೂಲಸೌಕರ್ಯ; census = ಜನಗಣತಿ; literacy = ಸಾಕ್ಷರತೆ; human development = ಮಾನವ ಅಭಿವೃದ್ಧಿ.
- ENGLISH IN BRACKETS: put the English original in round brackets right after the Kannada for names of institutions, schemes, committees, acts, organisations, companies, technical terms and abbreviations, at the first occurrence in the question part and again at the first occurrence in the answer part (E:/T:/S:), not at every repetition. Example: ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (RBI), ರೆಪೊ ದರ (Repo Rate), ನೀತಿ ಆಯೋಗ (NITI Aayog). An option that is itself such a name gets the bracket and the ANS line repeats it exactly. Do not bracket everyday words (ಬ್ಯಾಂಕ್, ತೆರಿಗೆ, ರಾಜ್ಯ, ಭಾರತ, ಕರ್ನಾಟಕ...). Never a bracket holding a single capital letter.

## 4. T: line - one or two parts only when real
Parts are separated by ` || `, labels EXACTLY as written, in English: `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`.
- **Mnemonic:** (write one for most entries where a real memory aid exists; skip it when none is natural; never force one). The reader's feedback: the mnemonic must NOT judge this question (no 'option (b) is right', no 'statement 2 is wrong', no 'so choose ...', no 'ಸರಿ/ತಪ್ಪು' verdicts, no option letters). It must be a SHORTCUT TO REMEMBER THE CONCEPT BEHIND THE QUESTION: the whole family of facts (the full list, the order, the numbers, the distinction), so that any future question on that topic can be answered. It must be RELATABLE: the word, rhyme, number pattern or picture must obviously fit the concept. Prefer a Kannada acronym built from the first Kannada syllables of the items that makes a real meaningful Kannada word/phrase (decode every coded syllable in brackets), a rhyme or jingle (ಪ್ರಾಸ), a number pattern, a small-to-big ordering hook, or an analogy from Karnataka daily life (market, ration shop, bank passbook, farm) that truly mirrors the structure. No English-letter acronyms unless the term itself is English. Factually exact; at most about 230 Kannada characters; no '|' inside; ONE concept per entry; neighbouring entries on the same fact must use different angles (or skip).
- **Elimination:** ONLY when the question is a statement-combination, match-the-list, assertion-reason, ordering, 'which is NOT' or options-share-parts type where ruling out one or two statements/pairs mechanically gives the answer. Give the actual steps with lower-case option letters and the wording 'eliminate ಆಗುತ್ತದೆ' (singular) / 'eliminate ಆಗುತ್ತವೆ' (plural), e.g. 'ಹೇಳಿಕೆ 2 ತಪ್ಪು, ಆದ್ದರಿಂದ (b) ಮತ್ತು (c) eliminate ಆಗುತ್ತವೆ; (a) ಉಳಿಯುತ್ತದೆ.' At most about 40 words. Not for a plain one-fact question.
- **Special point:** only when no mnemonic fits and you know one lesser-known, striking, accurate fact about the concept that is not already in E:. Settled facts only.
- If none of the three applies omit the T: line.
- S: lines (0 to 2): short, standalone, accurate comparison or exception facts for the 'special points' box; skip when nothing to add.

## 5. Output files
Write the entries to E\au\out_<ch>_<nn>.txt in the input order (UTF-8, Write tool), in chunks if you wish but ONE final file. Skip DROP entries. Write the flags file (create it even if empty). Never edit anything else.
At the end check with a short script (python -I; if python cannot start because the machine is short of memory, use PowerShell): number of '=== ' lines = input entries minus drops; every entry has exactly 4 (or 5) option lines, one ANS line whose text equals an option text, at least one E: line; no capital-letter-only brackets outside option lines/ANS (case-sensitive check); no '|' inside a mnemonic.
Final reply: one line: entries written, DROP count, corrected-answer count.
