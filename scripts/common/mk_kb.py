src = open("build_book_kn.py", encoding="utf-8").read()
rep = [
    ('return "ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು" if', 'return "ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು (Probable and High-Yielding Practice MCQs)" if'),
    ('<h2 class="part">ಪ್ರಶ್ನೆಗಳು</h2>', '<h2 class="part">ಪ್ರಶ್ನೆಗಳು (Questions)</h2>'),
    ('<h2 class="part">ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು</h2>', '<h2 class="part">ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers and Explanations)</h2>'),
]
for a, b in rep:
    if a not in src: raise SystemExit("pattern not found: " + a[:40])
    src = src.replace(a, b)
open("build_book_kb.py", "w", encoding="utf-8").write(src)
print("ok")
