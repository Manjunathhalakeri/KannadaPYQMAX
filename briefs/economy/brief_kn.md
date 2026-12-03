# Brief KN: transcribe Kannada ECONOMICS MCQ pages (scanned book "Brahmastra Arthashastra") into English JSON lines

Folder E = E:\History_Kannada_Book\work\eco

Your task names page images E\kn_png\br_<NNN>.jpg and the output file E\kn_out\<name>.jsonl.
The pages are Kannada previous-year MCQs on ECONOMICS (Karnataka and all-India: KAS, KPSC, FDA, SDA, PSI, KEA, KES, RRB, bank and other exams). The PDF has NO text layer, so READ THE IMAGES with the Read tool (view each page image; read it again if small text is unclear). Layout: each page has two columns of numbered questions ("69)", "70)" ...), options labelled ಎ) ಬಿ) ಸಿ) ಡಿ) (= a b c d, some questions have ಇ) = e), the exam name in brackets at the end of the stem or under it, and a line at the BOTTOM of the page "ಉತ್ತರಗಳು : 69) ಡಿ, 70) ಬಿ, 71) ಎ ..." which is the answer key for the questions on that page. Chapter title pages, contents, cover, blank pages and pages without questions: skip.
There are NO printed explanations.

For EVERY question on your pages write ONE JSON object per line (a question that begins on a page that is not yours: skip; one that is cut at the end of your range: write what is visible with "part": true):
{"src":"br","ref":"<printed question number>","page":<page number from the file name>,"tags":"<exam tags printed, e.g. KAS-2010; several joined with '; '; '' if none>","lang":"kn","stem":"<question translated to clear English; keep statement / list lines on their own lines separated by \\n>","opts":["<option a in English>","<b>","<c>","<d>"],"ans":"a|b|c|d|e","expl":"","hi":"<the question stem in Kannada exactly as printed, short>"}
Rules
- ans = the letter for the answer printed in the "ಉತ್ತರಗಳು" line for that question number (ಎ=a, ಬಿ=b, ಸಿ=c, ಡಿ=d, ಇ=e). Be careful to match the question number to its answer. If the answer is missing/unreadable write "?" . If you are certain the printed answer is wrong keep it in ans and add "chk": "<correct letter and reason>".
- Translate to clear English using standard economics terms (GDP, repo rate, fiscal deficit, RBI, NABARD, KCC, MGNREGA ...). Keep Indian and Karnataka proper names in common English spelling. Match-the-column questions (ಪಟ್ಟಿ 1 / ಪಟ್ಟಿ 2 with codes): put both lists in stem lines and the code options in opts. Four options (five where the page shows ಇ).
- Skip a question only if a picture/graph/table is essential and cannot be written in words: then write it with "img": true and your best textual description in the stem.
- Output valid JSON, UTF-8, one object per line, no trailing text. Write the file with the Write tool (one final file).
- At the end verify with a short Python script (python -I) that every line parses as JSON and has 4 or 5 opts and ans in abcde? . Final reply: one line: questions written, pages skipped.
