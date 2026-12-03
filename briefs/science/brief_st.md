# Brief ST: structure one General Science chapter (repeats, sub-topics, wrong-chapter items)

E = E:\History_Kannada_Book\work\sci
Your task gives one chapter code Sxx and its input file E\st\in_Sxx.txt. The file lists every question of the chapter in the form
`gid | en | stem (short) | options (short)`. The questions were already de-duplicated by a first pass, but some repeats may remain (the same exam question asked in two books, one of them translated from Kannada or Hindi), and the sorting into chapters was done quickly, so some questions are in the wrong chapter. Read the chapter title and scope for your code in E\chapters.txt.

## Do three things
1. REPEATS: find questions that are the same question as another question of this chapter (same fact tested, same correct answer; wording and option order may differ). Write `REMOVE | laterGid | keptGid | reason` where the later gid is removed. Use `SEE | gidX | keptGid | reason` when the two questions test the SAME fact in a different form (different options/statements) so that one explanation would serve both; the kept question must be a different gid that is not itself removed. Be strict: a different scheme, year, committee, number, institution or exception means KEEP (no line).
2. WRONG CHAPTER: if a question clearly belongs to another chapter of E\chapters.txt (not just borderline), write `MOVE | gid | Syy | reason`. Do this only when you are sure. Use `MOVE | gid | X | not science` for items that are not science at all.
3. SUB-TOPICS: divide the chapter into 4 to 10 sub-topics in a sensible teaching order (for example for nuclear science: radioactivity and decay, fission and reactors, fusion, nuclear weapons, X-rays and photoelectric effect, particle physics). Give each a number, a Kannada title and an English title. Then assign EVERY remaining question (not removed, not moved) to exactly one sub-topic.

## Output
Write ONE file E\st\out_Sxx.txt, plain UTF-8, with these line types only:
`TOPIC | n | Kannada title | English title`   (one per sub-topic, n = 1,2,3...)
`REMOVE | laterGid | keptGid | reason`
`SEE | gid | keptGid | reason`
`MOVE | gid | Syy | reason`
`SUB | gid | n`    (one SUB line for every question that stays in the chapter, including SEE questions)
Never write two decisions for the same gid (a REMOVE/MOVE gid gets no SUB line). Check at the end: number of SUB lines + REMOVE + MOVE = number of input questions. Final reply: one line: counts of REMOVE, SEE, MOVE and the number of sub-topics.


