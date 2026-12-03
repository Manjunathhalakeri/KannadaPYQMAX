# Brief CLS: assign Geography MCQs to book chapters

G = E:\History_Kannada_Book\work\geo
Read G\chapters.txt first: it lists the 25 chapters of a Geography book (code | Kannada and English title | scope). Your task names an input file G\cls\in_<nn>.txt with lines `gid | text` (a question stem with its options in short form, English). For EVERY line decide the single best chapter code (G01 ... G25) from your knowledge of geography.
Rules
- Judge by the fact tested. World physical geography facts about a particular continent or country (rivers, capitals, boundaries, islands, deserts) go to G09; world economic topics (crops, minerals, industries, trade, ports, organisations) to G10. India topics go to G12 to G23 by sub-topic; Karnataka-specific questions go to G24 even if the topic is a river or crop. A state-wise or place facts question about India goes to G22. Disaster and pollution questions go to G23 unless the question is purely about the physical process (earthquake mechanism: G04; cyclone formation: G05).
- Geography teaching, curriculum, NCERT pedagogy and geographical-thought questions go to G25.
- If a question truly fits two chapters choose the one where a student would look first.
- If a line is clearly not a geography question (physics, polity, history, arithmetic ...) write X.
- Output file G\cls\out_<nn>.txt (same nn as the input), one line per input line, same order, exactly: `gid | Gxx` (or `gid | X`), nothing else.
- Check at the end (use PowerShell or python -I; python may fail if memory is low, then count lines with PowerShell) that the number of output lines equals the number of input lines. Final reply: one line with the count of lines and how many were X.
