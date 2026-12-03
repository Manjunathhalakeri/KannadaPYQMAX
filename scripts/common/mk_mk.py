src = open("build_book_m2.py", encoding="utf-8").read()
def rep(a, b):
    global src
    if a not in src: raise SystemExit("pattern not found: " + a[:70])
    src = src.replace(a, b)
rep('ANSWER: (', 'ಉತ್ತರ: (')
rep("""h += '<p class="h">EXPLANATION</p>'""", """h += '<p class="h">ವಿವರಣೆ</p>'""")
rep('SPECIAL POINTS', 'ವಿಶೇಷ ಅಂಶಗಳು')
rep('IMPORTANT POINTS', 'ಪ್ರಮುಖ ಅಂಶಗಳು')
rep('<h2 class="part">QUESTIONS</h2>', '<h2 class="part">ಪ್ರಶ್ನೆಗಳು (Questions)</h2>')
rep('<h2 class="part">ANSWERS AND EXPLANATIONS</h2>', '<h2 class="part">ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers and Explanations)</h2>')
rep('return "Probable and High-Yielding Practice MCQs" if t.startswith("PART 1B") else t',
    'return "ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು (Probable and High-Yielding Practice MCQs)" if (t.startswith("PART 1B") or "1B" in t[:12]) else t')
rep('font-family: Arial, Helvetica, sans-serif; font-size:7.6pt; line-height:1.16;',
    "font-family: Arial, 'Nirmala UI', 'Tunga', sans-serif; font-size:7.6pt; line-height:1.3;")
rep('font-size:6.6pt; line-height:1.15;', 'font-size:6.6pt; line-height:1.28; table-layout:fixed;')
rep('p {{ margin:0 0 0.45mm 0; text-align:left; }}', 'p {{ margin:0 0 0.45mm 0; text-align:left; }}\np, li, td, th, h2, .mmt, .mmc {{ overflow-wrap:anywhere; }}')
rep('.mm {{ font-size:6.8pt; line-height:1.2; }}', '.mm {{ font-size:6.8pt; line-height:1.32; }}')
rep('    return " / ".join(outl)', '    outl = ["ಮಾದರಿ" if t == "Model" else t for t in outl]\n    return " / ".join(outl)')
rep('        elif re.match(r"^(List|Codes|Code|Act:|Provision:|Statement-|Reason|Assertion|Which|How many|Select|What is|Choose)", ln):\n            h += f\'<p class="st0">{inline(ln)}</p>\'\n        else:\n            h += f\'<p class="st">{inline(ln)}</p>\'',
    '        elif re.match(r"^(\\d{1,2}[.)]|\\(?[ivxIVX]{1,4}[.)]|[A-Ea-e][.)]|\\([a-eivx0-9]{1,4}\\))\\s", ln):\n            h += f\'<p class="st">{inline(ln)}</p>\'\n        else:\n            h += f\'<p class="st0">{inline(ln)}</p>\'')
# tip labels in Kannada (the source keeps the English tokens)
rep("def render_answer(qid):",
    'def klabel(s):\n    return s   # labels stay in English: Mnemonic, Elimination, Special point\n\ndef render_answer(qid):')
rep("""h += f'<p class="el">{inline(t)}</p>'""", """h += f'<p class="el">{klabel(inline(t))}</p>'""")
rep("""            if not t.startswith("**Elimination:**"): h += f'<p>{inline(t)}</p>'""",
    """            if not t.startswith("**Elimination:**"): h += f'<p>{klabel(inline(t))}</p>'""")
open("build_book_mk.py", "w", encoding="utf-8").write(src)
print("ok")
