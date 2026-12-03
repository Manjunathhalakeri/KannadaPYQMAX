# builds build_book_kn.py from build_book.py with Kannada labels and font
src = open("build_book.py", encoding="utf-8").read()
rep = [
    ('ANSWER: (', 'ಉತ್ತರ: ('),
    ('<p class="h">EXPLANATION</p>', '<p class="h">ವಿವರಣೆ</p>'),
    ('<b>Elimination logic:</b>', '<b>ತಪ್ಪು ಆಯ್ಕೆಗಳ ನಿವಾರಣೆ:</b>'),
    ('IMPORTANT POINTS', 'ಪ್ರಮುಖ ಅಂಶಗಳು'),
    ('SPECIAL POINTS', 'ವಿಶೇಷ ಅಂಶಗಳು'),
    ('<h2 class="part">QUESTIONS</h2>', '<h2 class="part">ಪ್ರಶ್ನೆಗಳು</h2>'),
    ('<h2 class="part">ANSWERS AND EXPLANATIONS</h2>', '<h2 class="part">ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು</h2>'),
    ('return "Probable and High-Yielding Practice MCQs" if t.startswith("PART 1B") else t',
     'return "ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು" if (t.startswith("PART 1B") or "1B" in t[:12]) else t'),
    ('font-family: Arial, Helvetica, sans-serif; font-size:7.6pt; line-height:1.16;',
     "font-family: Arial, 'Nirmala UI', 'Tunga', sans-serif; font-size:7.6pt; line-height:1.3;"),
    ('font-size:6.6pt; line-height:1.15;', 'font-size:6.6pt; line-height:1.28;'),
    ('    return " / ".join(outl)', '    outl = ["ಮಾದರಿ" if t == "Model" else t for t in outl]\n    return " / ".join(outl)'),
    ('        elif re.match(r"^(List|Codes|Code|Act:|Provision:|Statement-|Reason|Assertion|Which|How many|Select|What is|Choose)", ln):\n            h += f\'<p class="st0">{inline(ln)}</p>\'\n        else:\n            h += f\'<p class="st">{inline(ln)}</p>\'',
     '        elif re.match(r"^(\\d{1,2}[.)]|\\(?[ivxIVX]{1,4}[.)]|[A-Ea-e][.)]|\\([a-eivx0-9]{1,4}\\))\\s", ln):\n            h += f\'<p class="st">{inline(ln)}</p>\'\n        else:\n            h += f\'<p class="st0">{inline(ln)}</p>\''),
]
for a, b in rep:
    if a not in src:
        raise SystemExit("pattern not found: " + a[:60])
    src = src.replace(a, b)
open("build_book_kn.py", "w", encoding="utf-8").write(src)
print("ok")
