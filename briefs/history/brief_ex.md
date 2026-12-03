# Brief EX: extract History MCQs from a source PDF into JSONL records

SP = C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad
Source PDFs are in C:\Users\SCL\Downloads (exact names are in your task). Python with PyMuPDF (`import pymupdf`) is installed. Never name a script inspect.py (it shadows the standard library). Write your scripts and outputs ONLY under SP\hist (outputs under SP\hist\raw). Do not edit anything else.

## Goal
Turn every multiple-choice question of your source (or page range) into ONE JSON object per line (UTF-8, ensure_ascii=False) in the output file named in your task. Fields:

    {"src": "<source code>", "ref": "<number printed in the source, or page.position>", "page": <pdf page number, 1-based>,
     "tags": "<exam name and year exactly as printed near the question, e.g. 'UPPCS Pre 2008' or 'CDS (I) 2014'; '' if none printed>",
     "lang": "en" or "kn",
     "stem": "<question text; for statement / list / assertion-reason questions keep ALL lines (statements 1., 2., 3., 'Select the correct answer...', List-I / List-II rows, codes) joined with \n>",
     "opts": ["<text of option a>", "<b>", "<c>", "<d>"],
     "ans": "a" | "b" | "c" | "d" | "?",
     "expl": "<the source's own explanation / solution text for this question if printed, cleaned; else ''>"}

Rules
- opts hold the option TEXT without the letter label; always 4 options when the question has 4 (keep 'Both 1 and 2', '1 and 3 only' etc. as text). If a question has a different number of options, keep what is there.
- ans is the correct option letter in lower case. Kannada letters: ಎ=a, ಬಿ=b, ಸಿ=c, ಡಿ=d. If the answer is not given or you cannot read it with certainty use "?".
- Fix obvious extraction noise: zero-width characters (\u200b, \u200c, \u200d), hyphenation, broken lines inside a sentence (join them), page headers/footers, watermarks, stray page numbers, 'YCT', 'Pinnacle', Telegram links and similar publisher marks. Keep the real exam tag text. Do not add publisher names anywhere.
- Do NOT rewrite, translate or 'improve' the question or the options: copy faithfully. Do not invent explanations.
- Keep every question, including repeated ones (de-duplication happens later). Skip only non-question material (theory notes, headings, indexes). Where a source gives theory notes that follow a question, put the notes for that question into expl only if they are clearly about that question; otherwise leave expl ''.
- Bilingual (English + Hindi) sources: use ONLY the English text; drop the Hindi part (it may appear as garbled Latin-looking characters such as 'Ø', 'Fkeâ', 'ceW': that is Hindi in a legacy font; remove it).

## Method
1. For TEXT sources a text dump already exists: SP\hist\txt_<code>.txt, pages marked '=====PAGE n====='. Look at the layout (and render a few pages with PyMuPDF to PNG and view them with the Read tool if the text order looks wrong). Write a parser script SP\hist\parse_<code>.py that produces the JSONL, run it, then VERIFY: the count of questions vs the numbering in the source (report any gaps), every record has stem and options and an answer, then print ~15 random records and check them against the page. Fix the parser until clean. Report counts of records with ans '?' and any known losses.
2. For IMAGE sources (scanned pages) there is no text layer and no OCR tool. Render each page of your range to PNG with PyMuPDF (dpi 120-140; crop or zoom with clip= for small print if needed), open it with the Read tool and read every question carefully. Tick marks (check marks drawn next to an option) show the correct answer in the English image sets; in the Kannada book the answers are printed in a key at the end of each chapter. Type the JSONL yourself. Work in small steps: append to your output file after each page or two so partial work survives an interruption (resume from the last page written if the file already exists). When an answer tick is unclear use "?".
3. Final reply: one line with the output file, number of records, number with ans '?'.
