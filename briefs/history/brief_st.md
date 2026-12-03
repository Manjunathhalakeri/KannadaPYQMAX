# Brief ST: structure one History chapter (cross-language repeats, sub-topics, wrong-chapter items)

SP = C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad
Your task gives one chapter code Hxx and its input file SP\hist\st\in_Hxx.txt. The file lists every question of the chapter in the form
`gid | L | stem (short) | options (short)` where L is `en` (English) or `kn` (Kannada, taken from a Kannada exam book). The questions were already de-duplicated inside each language, but a Kannada question may repeat an English one (the same exam question asked in both books), and the sorting into chapters was done quickly, so some questions are in the wrong chapter. Read the chapter title and scope for your code in SP\hist\chapters.txt.

## Do three things
1. REPEATS ACROSS LANGUAGES: find each `kn` question that is the same question as an `en` question of this chapter (same fact tested, same correct answer; wording and option order may differ). Also find `en`-`en` or `kn`-`kn` repeats you notice. Write `REMOVE | laterGid | keptGid | reason` where the removed one is the `kn` question (if both are en or both kn, the later gid is removed). Use `SEE | gidX | keptGid | reason` when the two questions test the SAME fact in a different form (different options/statements) so that one explanation would serve both; the kept question must be a different gid that is not itself removed. Be strict: a different person, date, place or exception means KEEP (no line).
2. WRONG CHAPTER: if a question clearly belongs to another chapter of SP\hist\chapters.txt (not just borderline), write `MOVE | gid | Hyy | reason`. Do this only when you are sure. Use `MOVE | gid | X | not history` for non-history items.
3. SUB-TOPICS: divide the chapter into 4 to 10 sub-topics in a sensible teaching order (for example for the Mauryas: Chandragupta and Bindusara, Ashoka and his edicts, administration and Arthashastra, society and economy, art and decline). Give each a number, a Kannada title and an English title. Then assign EVERY remaining question (not removed, not moved) to exactly one sub-topic.

## Output
Write ONE file SP\hist\st\out_Hxx.txt, plain UTF-8, with these line types only:
`TOPIC | n | Kannada title | English title`   (one per sub-topic, n = 1,2,3...)
`REMOVE | laterGid | keptGid | reason`
`SEE | gid | keptGid | reason`
`MOVE | gid | Hyy | reason`
`SUB | gid | n`    (one SUB line for every question that stays in the chapter, including SEE questions)
Never write two decisions for the same gid (a REMOVE/MOVE gid gets no SUB line). Check at the end: number of SUB lines + REMOVE + MOVE = number of input questions. Final reply: one line: counts of REMOVE, SEE, MOVE and the number of sub-topics.
