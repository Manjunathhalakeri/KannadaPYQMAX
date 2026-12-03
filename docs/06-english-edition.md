# 06 · The English edition

The English edition is **not** machine translation of the printed book. It is a second authoring pass: AI agents
translate each finished Kannada entry into English under strict rules, then the same builders produce the book.

## Flow

```
au/out_Sxx_NN.txt   (finished Kannada entries)
      |  mk_enin.py   remove the questions listed in fx/drop_Sxx.txt  (numericals) -> au_enin/out_Sxx_NN.txt
      v
 agents (brief_en.md)  translate  -> au_en_raw/out_Sxx_NN.txt
      |  check_en.py   independent validation of EVERY file against its input
      |  check_en.py merge   re-insert the Kannada blocks of the dropped questions (they are skipped at build time)
      v
au_en/out_Sxx_NN.txt
      |  assemble_en.py Sxx  -> book_en/Sxx/{src,dd,meta,q_,a_,points_}
      |  build3se.py Sxx     (NUMDROP set)   -> chSxx_se_raw3.pdf
      v
 finish_se.py  KEYSUF=se  -> the whole book
```

Why the dropped questions are kept in `au_en/` as Kannada blocks: the builder numbers questions over the full list
and then drops the ids, so the English book keeps exactly the same question numbers as the Kannada book. The
Kannada text never reaches the printed page because `NUMDROP` omits those ids.

## Translation rules (`brief_en.md`)
* Same entries, same order, same option letters and count, same `GID | TAGS` header, same `SEE:` lines; nothing added
  or removed.
* The `ANS:` text must equal its option text exactly; the answer letter must equal the Kannada answer letter.
* Capital `(A)`–`(D)` only in option lines and `ANS:`; lower case elsewhere; exceptions `Assertion (A):` and
  `Reason (R):`; list matching `List-I:`, `List-II:`, `Codes:`; statement numbering kept.
* Translate faithfully into clear, formal exam-book English. Where the Kannada gives an English term in brackets, use
  the English term itself. Do not change facts, figures, units, formulas or the answer.
* **Bold** the same key phrases as the Kannada (3 to 6 per entry); `**` markers balanced.
* **Mnemonics are re-authored.** A Kannada mnemonic's wordplay cannot be translated, so the agent writes a *new*
  English memory aid for the same concept (acronym that spells a word, rhyme, number pattern, analogy), no verdicts,
  no option letters, at most about 200 characters, no `|`. If the Kannada entry has no mnemonic, none is added.
* **Elimination** is translated with lower-case letters and the words "eliminated" / "remains". **Special point** and
  `S:` lines are translated.
* No Kannada script may remain anywhere.

Later, one more instruction was added to the agent prompt: *if an option or stem in the Kannada is truncated or
garbled and cannot be reconstructed with certainty, translate what is there and list the GID in the final reply; do
not invent content.* (An early agent had completed a truncated option with a wrong formula; see the issues ledger.)

## Independent validation (`check_en.py`)
For every translated file, compared against its input file:
* same GID list and order, same number of options per entry, exactly one `ANS`, `ANS` text equals one option text,
  same answer letter as the Kannada, at least one `E:`,
* no Kannada characters (U+0C80 to U+0CFF) in the output,
* no lone capital letter in brackets in the body (case-sensitive; apart from the Assertion/Reason labels),
* `**` balanced per entry.

Why it exists: many agents reported "no problems" after checks that were case-insensitive in PowerShell (so
every lower-case `(a)` was flagged and then ignored) or that skipped some rules. The independent script is the one
that counts. `check_en.py merge` writes `au_en/` only for files that pass.

## Source defects found while translating
Agents noticed hundreds of small defects in the Kannada source (truncated options, lost superscripts, misspelt
names, contradictory explanations). Policy: fix an obvious misspelling to the standard term; keep an
unreconstructable garble as printed; never change an answer key; log every case in
`data/science/english-translation-issues.txt` for human review (see [10-known-issues.md](10-known-issues.md)).

## Output
`Science_Whole_Book_Colour_English_NoNumericals.pdf`: 1,266 pages, 13,068 questions, same style as the other English
books. The English edition of the original book with the numericals kept was not produced.
