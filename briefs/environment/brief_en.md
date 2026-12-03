# Brief EN: write the ENGLISH version of finished Kannada Environment and Ecology MCQ entries

E = E:\History_Kannada_Book\work\env
Your task names input files E\au_enin\out_V<cc>_<nn>.txt (about 20 finished entries each of a Kannada-medium competitive-exam Environment and Ecology book: ecology, biodiversity, pollution, climate change, protected areas, environmental law) and, for each, an output file E\au_en_raw\out_V<cc>_<nn>.txt. Write the SAME entries in English for an English-medium aspirant. The reader must get the exact same book, in English: same questions, same options in the same order, same answer, same explanation, with an English mnemonic.

## Grammar (script-parsed: keep it EXACTLY as in the input)
    === GID | TAGS
    <question stem in English>
    <statement / list lines, same order, each on its own line>
    (A) <option text>
    (B) ...
    ANS: (X) <correct option text, copied exactly from the option line>
    E: <explanation paragraph>
    E: <second paragraph if needed>
    T: **Mnemonic:** <text> || **Elimination:** <text> || **Special point:** <text>
    S: <optional bullet>
- Keep every `=== GID | TAGS` header line exactly as in the input (same GID, same tags). Keep an input `SEE: GID` line exactly where it is.
- Same number of entries, same order, same option letters and count; nothing added or removed. A blank line between entries.
- The ANS text must equal its option text exactly (character for character).
- Options use capital (A)-(D)/(E) in the options lines and ANS only. Everywhere else (E:, T:, S:) refer to options with lower-case (a)-(d). Never write a lone capital letter in brackets elsewhere, except the standard assertion-reason labels `Assertion (A):` and `Reason (R):` in the stem. List-matching: `List-I:`, `List-II:`, `Codes:`. Statements keep their numbering (1., 2., 3.).

## Content
- Translate faithfully into clear, formal exam-book English. Where the Kannada gives an English term in brackets, use the English term itself (no Kannada, no brackets needed). Use standard English environmental terms and official names (MoEFCC, NGT, IUCN, UNFCCC, Ramsar, CITES...). If the Kannada text lost something, use your own knowledge of science to give the standard English wording. Do not change facts, figures, units, formulas or the answer. Numbers, symbols, units and chemical formulas stay exactly as they are.
- **bold** the same key phrases that the Kannada bolds (3 to 6 per entry); keep `**` markers balanced.
- Explanation (E:): the same 2 to 4 short sentences, decisive fact first.
- T: line keeps the same parts, labels EXACTLY `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`, separated by ` || `, no `|` inside a part.
  - **Mnemonic:** a Kannada mnemonic cannot be translated word for word (its wordplay is Kannada). Write a NEW English memory aid for the SAME concept: an acronym of the items' first letters that forms a real word or phrase (decode each letter), a rhyme, a number pattern, or a simple everyday analogy that truly mirrors the structure; a well-known English mnemonic may be used if it truly fits. It must not judge the question (no 'option (b) is right', no 'so choose'), must not contain option letters, must be factually exact, at most about 200 characters. If the Kannada entry has no Mnemonic part, do not add one.
  - **Elimination:** translate the steps, with lower-case option letters and the wording 'eliminated' / 'remains', e.g. 'Statement 2 is wrong, so (b) and (c) are eliminated; (a) remains.' Only where the Kannada has it.
  - **Special point:** translate; only where the Kannada has it.
- S: lines: translate each one.
- Never leave Kannada script anywhere in the output.

## Output
For each input file write the entries to its output file in input order (UTF-8, Write tool), ONE final file per input; the folder E\au_en_raw exists. Never edit anything else. Then check with a short script (python -I with a utf-8 stdout; PowerShell if python cannot start): number of '=== ' lines equals the input's; every entry has the same option count as the input, one ANS line whose text equals an option text, at least one E: line; no Kannada characters (U+0C80 to U+0CFF) anywhere; no lone capital letter in brackets outside option lines/ANS and the Assertion/Reason labels; no '|' inside a mnemonic; `**` balanced per entry.
Final reply: one line: entries written.
