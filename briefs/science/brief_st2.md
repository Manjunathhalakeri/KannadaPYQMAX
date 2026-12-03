# Brief ST2: assign the questions of a chunk of a General Science chapter to its sub-topics

E = E:\History_Kannada_Book\work\sci
Your task names a chapter code Sxx and a chunk number NN. Read the chapter's sub-topics in E\st\topics_Sxx.txt (lines `TOPIC | n | Kannada | English`) and the chapter title/scope in E\chapters.txt. The input is E\st\in_Sxx_NN.txt: lines `gid | en | stem (short) | options (short)`. Decide for EVERY line:
1. SUB: the one sub-topic number (the fact tested decides). Every question stays in the chapter (do NOT move anything to another chapter).
2. Optionally, REPEATS inside this chunk only: if a question is the same question as another in this chunk (same fact, same correct answer), write `REMOVE | laterGid | keptGid | reason` (later gid removed); use `SEE | gid | keptGid | reason` when two questions test the same fact in a different form so one explanation serves both. Be strict: a different number, year, name, unit, exception or formula means KEEP. A REMOVEd gid gets no SUB line.
Output ONE file E\st\out_Sxx_NN.txt (UTF-8), line types only:
`SUB | gid | n`
`REMOVE | laterGid | keptGid | reason`
`SEE | gid | keptGid | reason`
Check: number of SUB lines + REMOVE lines = number of input lines; never two decisions for one gid. Final reply: one line: counts of SUB, REMOVE, SEE.
