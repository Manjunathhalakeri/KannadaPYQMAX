# Brief EN: write the ENGLISH version of finished Kannada Indian Polity MCQ entries

E = E:\History_Kannada_Book\work\pol
Your task names an input file E\en_in\Kxx_<stem>.txt (about 4 to 6 finished, long-form entries of a Kannada-medium competitive-exam book) and an output file E\en_out\Kxx_<stem>.txt. Write the SAME entries in English for an English-medium aspirant. The reader must get the exact same book, in English: same questions, same options in the same order, same answer, same explanation, with an English mnemonic.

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
- Translate faithfully into clear, formal exam-book English. Where the Kannada gives an English term in brackets, use the English term itself (no Kannada, no brackets needed). Use official English names (Article numbers, Acts, Committees, Amendments). If the Kannada text lost something, use your own knowledge of the Indian Constitution, polity and governance to give the standard English wording. Do not change facts, figures or the answer.
- **bold** the same key phrases that the Kannada bolds (3 to 6 per entry); keep `**` markers balanced.
- Explanation (E:): the same 2 to 4 short sentences, decisive fact first.
- T: line keeps the same parts, labels EXACTLY `**Mnemonic:**`, `**Elimination:**`, `**Special point:**`, separated by ` || `, no `|` inside a part.
  - **Mnemonic:** a Kannada mnemonic cannot be translated word for word (its wordplay is Kannada). Write a NEW English memory aid for the SAME concept: an acronym of the items' first letters that forms a real word or phrase (decode each letter), a rhyme, a number pattern, or a simple everyday analogy that truly mirrors the structure. It must not judge the question (no 'option (b) is right', no 'so choose'), must not contain option letters, must be factually exact, at most about 200 characters. If the Kannada entry has no Mnemonic part, do not add one.
  - **Elimination:** translate the steps, with lower-case option letters and the wording 'eliminated' / 'remains', e.g. 'Statement 2 is wrong, so (b) and (c) are eliminated; (a) remains.' Only where the Kannada has it.
  - **Special point:** translate; only where the Kannada has it.
- S: lines: translate each one.
- Never leave Kannada script anywhere in the output.

## Output
Write the entries to the output file in input order (UTF-8, Write tool), ONE final file; create the folder E\en_out if it does not exist. Never edit anything else. Then check with a short script (PowerShell if python cannot start): number of '=== ' lines equals the input's; every entry has the same option count as the input, one ANS line whose text equals an option text, at least one E: line; no Kannada characters (U+0C80 to U+0CFF) anywhere; no lone capital letter in brackets outside option lines/ANS and the Assertion/Reason labels; no '|' inside a mnemonic.
Final reply: one line: entries written.

## Extra rules for Polity
- The input may also contain topic heading lines that start with `### ` (for example `### 1.1 <Kannada title> (<English title>)`). Keep them in place, one per line, and write them in English only, e.g. `### 1.1 Company Rule, 1773-1853: Regulating Act, Pitt`s India Act and the Charter Acts` (take the English title from the brackets).
- Entry ids look like `=== RA1 | TAGS` (letters and digits); keep them and the tags exactly. The tags may contain Kannada words (for example an exam name); transliterate or translate them into English (e.g. `PU ಉಪನ್ಯಾಸಕರ-2008` -> `PU Lecturer-2008`) so no Kannada remains.
- Keep any `SEE: ID` line exactly where it is.
- Do not write the file if the input is empty; in that case reply "empty".

## Extra rules for table / mind-map files (files named X_Kxx_NN.md)
Some tasks give an input `E\en_in\X_Kxx_NN.md` and an output `E\en_out\X_Kxx_NN.md`. These hold blocks that begin `## after=<ID>` followed by a `### title` line and then either a markdown table (lines starting with `|`) or a mind map (a line `@mindmap <title>` followed by `- label (English): text` lines). Translate every block into English with the SAME structure: keep each `## after=<ID>` line exactly, the same number of blocks, table rows/columns, `|---|` separator rows and `@mindmap` / `- ` lines. Where a label is `kannada (English)`, keep just the English. Keep `**bold**` markers where present. No Kannada characters may remain. Reply with one line: blocks written.


