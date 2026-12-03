# Brief DD: decide which candidate question pairs of a History MCQ pool are repeats

SP = C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad
Your task prompt gives candidate files SP\hist\dedup\cand_<tag>_<nn>.txt. Read each completely (UTF-8). Each lists questions (ID, source and exam tag, stem, options, printed answer letter) and a list of PAIRS "earlierID laterID" found by word overlap. Word overlap is only a hint: many pairs are NOT repeats (same topic, different fact), so judge every pair on meaning using your own knowledge of Indian and world history. The pool merges many previous-year books, so the same exam question often appears several times with small changes. The printed answer letters can occasionally be wrong (they came from scanned ticks); judge by the facts.

For every pair choose exactly one verdict:
1. REMOVE: the later question is the same question as the earlier one with minimal changes: same fact tested, same correct answer content, same statements/options (wording changes, option order shuffled, a different exam tag, a trivial rephrase). Reading both adds nothing. The later one will be deleted and its exam tag merged into the earlier one.
2. SEE: the questions differ clearly in form or options (different statements, a 'which is NOT' version, a different set of options, assertion-reason vs plain, a different angle on the SAME fact), but the correct answer rests on the SAME fact or concept, so the later explanation would only repeat the earlier one. The later question stays and its explanation becomes 'see question N'. Use SEE only when the earlier explanation really explains the later answer too; when the later one asks about a different person, date, place, ruler or exception, it is NOT a repeat.
3. KEEP: a different question (or only loosely related). Write no line for KEEP pairs.
When unsure between SEE and KEEP choose KEEP. When unsure between REMOVE and SEE choose SEE.
Rules: (a) the earlier question (smaller ID) is the one kept in full, so write the later ID first. (b) Never write two lines for the same later ID; if one later question repeats several earlier ones, pick the earliest as target. (c) Do not point to a question that is itself the later side of another line; follow the chain to the first question. (d) For REMOVE the correct answer content must be the same (check the facts, not just the letter); for SEE the answer letters may differ.

Output (one file per cand file): SP\hist\dedup\dd_<tag>_<nn>.txt (same suffix as the cand file), plain UTF-8, one line per decision, no other text:
REMOVE | laterID | earlierID | few-word reason
SEE | laterID | earlierID | few-word reason
Create the file even if empty. Never modify any other file. Final reply: one line: pairs examined, REMOVE count, SEE count.
