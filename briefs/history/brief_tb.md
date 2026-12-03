# Brief TB: comparison tables and mind maps (Kannada) for one History chapter

SP = C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad
Your task gives a chapter code Hxx. Read SP\hist\book\Hxx\src_Hxx.txt (the finished Kannada question and answer entries of the chapter: `=== GID | tags`, stem, options, ANS, E:, T:, S: lines, with `### n.m title` sub-topic headings) and write ONE file SP\hist\book\Hxx\extras_tb.md with Kannada comparison tables, timelines and mind maps that make the chapter easy to revise. Each block is printed right after the answer of the question you name.

Block formats (a script parses them; keep exactly):
Table block:
## after=GID
### Short title in Kannada (English key words in brackets)
| Head 1 | Head 2 | Head 3 |
|---|---|---|
| cell | cell | cell |
(2 to 4 columns, 3 to 9 rows, short cells, **bold** sparingly.)
Mind map block:
## after=GID
### Short title
@mindmap Central idea (2 to 5 words)
- Branch label: leaf; leaf; leaf
- Branch label: leaf; leaf
(3 to 6 branches, 1 to 4 leaves per branch separated by ';', each leaf at most 7 words, branch label at most 4 words, no ':' inside a branch label, no '|' anywhere.)

What to add: where the questions of a sub-topic involve a sequence of rulers or events (timeline table with years), a set of parallel items (dynasty: capital, founder, famous ruler, monument/work), a contrast (Buddhism vs Jainism, Early vs Later Vedic, Moderates vs Extremists, Mughal vs Sultanate administration), a list that students must memorise (the Eight Ashtadiggajas, the Navaratnas, the Acts of 1773-1858), or a map-like grouping (sites by region). Mind maps for topics with natural branches (a dynasty: rulers, administration, art, literature, foreign accounts). Aim for roughly one table per 8 questions and one mind map per 18 questions of the chapter (fewer for tiny chapters, at most about 35 blocks per 300 questions), at most one block per GID, name only GIDs that exist in your src file, choose the GID of the question whose topic the block explains (preferably the first question on that topic so students see it early).
Every cell and leaf must be a settled, certain fact consistent with the explanations in the src file; if unsure of a fact leave it out. Years as ASCII digits with ಕ್ರಿ.ಪೂ./ಕ್ರಿ.ಶ. as needed. Kannada with English key words in brackets in titles and header cells (e.g. ಮೌರ್ಯ ಸಾಮ್ರಾಜ್ಯ (Mauryan Empire)). No em-dashes.
Write the file in pieces if long (append as you go). At the end check with a short Python script that every `## after=` id exists in the src file and no id repeats. Final reply: one line: number of tables and mind maps.
