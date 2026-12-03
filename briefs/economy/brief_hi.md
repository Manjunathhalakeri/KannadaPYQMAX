# Brief HI: transcribe Hindi ECONOMICS MCQ pages (scanned fonts) into English JSON lines

Folder E = E:\History_Kannada_Book\work\eco

Your task names page images E\hi_png\gd_<NNN>.jpg (RRB Group D economics chapter-wise book) and the output file E\hi_out\<name>.jsonl.
The pages are Hindi (Devanagari) previous-year MCQs on ECONOMICS (some stems may carry a short English phrase in brackets) with the printed answer and a printed explanation ("Ans. (x):" then text). Some pages are cover/contents/blank: skip those. The PDF text layer is garbled, so READ THE IMAGES with the Read tool (view each page image; read it again if small text is unclear).

For EVERY question on your pages (including a question that continues from the previous page or onto the next page of your range: if its beginning is on a page that is NOT yours, skip it; if its end is on a page that is not yours, still write it using the visible part and set "part": true) write ONE JSON object per line:
{"src":"gd","ref":"<printed question number>","page":<page number from the file name>,"tags":"<exam tags printed under the options, e.g. RRB Group D 01/09/2022 (Shift-III); several tags joined with '; '; '' if none>","lang":"hi","stem":"<question translated to clear English; keep statement/list lines on their own lines separated by \\n>","opts":["<option a in English>","<b>","<c>","<d>"],"ans":"a|b|c|d","expl":"<the printed explanation condensed to 2 to 4 English sentences keeping every concrete fact, name, number>","hi":"<the question stem in Hindi (Devanagari) exactly as printed, short>"}
Rules
- ans = the letter printed after "Ans." (a/b/c/d). If the printed answer is clearly wrong, still write what is printed in ans and add "chk": "<correct letter and reason>".
- Options: translate to clear English with the standard economics terms (GDP, repo rate, fiscal deficit, RBI, NABARD ...). Four options; if an option is only a number/name keep it as is. Match-the-column questions: put the lists in stem lines and the code options in opts.
- Skip a question only if a picture/map/table/graph is essential and cannot be written in words: then write it with "img": true and your best textual description in the stem.
- Do not invent facts that are not on the page for expl. Output valid JSON, UTF-8, one object per line, no trailing text. Write the file with the Write tool (one final file).
- At the end verify with a short Python script (python -I) that every line parses as JSON and has 4 opts and ans in abcd (except img questions). Final reply: one line: questions written, pages that were skipped.
