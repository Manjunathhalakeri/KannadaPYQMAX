import io, re, os
# generates English-edition copies of the Kannada pipeline scripts
here = os.path.dirname(os.path.abspath(__file__)); work = os.path.dirname(here)

# ---- assemble_en.py (in eco folder)
t = io.open(os.path.join(here, 'assemble_ch.py'), encoding='utf-8').read()
t = t.replace("'au/out_%s_%02d.txt'", "'au_en/out_%s_%02d.txt'")
t = t.replace("'book/%s'", "'book_en/%s'").replace("'book/%s/", "'book_en/%s/")
t = t.replace("kn, en = topics.get(s, ('', ''))\n        out.append('### %d.%d %s (%s)' % (num, s, kn, en))", "kn, en = topics.get(s, ('', ''))\n        out.append('### %d.%d %s' % (num, s, en))")
t = t.replace("""title = 'ಅಧ್ಯಾಯ %d: %s' % (num, chap.get(ch, ch))""",
              """_cn = chap.get(ch, ch); _m = re.search(r'\\(([^()]*)\\)\\s*$', _cn); _cn = _m.group(1) if _m else _cn
title = 'Chapter %d: %s' % (num, _cn)""")
t = re.sub(r"'title=%s\\nsub=.*?\\ndoctitle=Economy Chapter %d \(Kannada\)\\n' % \(title, num\)\)",
           "'title=%s\\nsub=Previous-year questions from UPSC CSE, SSC, RRB, TGT/PGT, KPSC/KSP/KEA and other state exams, each followed by its answer and explanation.\\ndoctitle=Economy Chapter %d (English)\\n' % (title, num))", t, flags=re.S)
t = t.replace("'../conv.py', 'book_en/%s'", "'../conv.py', 'book_en/%s'")
assert 'au_en/out_' in t and 'book_en/' in t and 'Chapter %d: %s' in t and 'English)' in t, 'assemble patch failed'
io.open(os.path.join(here, 'assemble_en.py'), 'w', encoding='utf-8').write(t)

# ---- build_book_en.py (in work folder)
b = io.open(os.path.join(work, 'build_book_c.py'), encoding='utf-8').read()
rep = [
 ('"ಮಾದರಿ" if t == "Model" else t', '"Model" if t == "Model" else t'),
 ('MNLABEL = "**ನೆನಪಿನ ಸೂತ್ರ (Mnemonic):**"', 'MNLABEL = "**Mnemonic:**"'),
 ('SEE_TXT = "ವಿವರಣೆಗಾಗಿ ಪ್ರಶ್ನೆ %d ನೋಡಿ (See Q. %d)"', 'SEE_TXT = "For the explanation, see Q. %d"'),
 ('(SEE_TXT % (num[SEE[qid]], num[SEE[qid]]))', '(SEE_TXT % num[SEE[qid]])'),
 ('ಉತ್ತರ: (', 'Answer: ('),
 ('<p class="vv">ವಿವರಣೆ:</p>', '<p class="vv">Explanation:</p>'),
 ('ಪ್ರಮುಖ ಅಂಶಗಳು', 'Key points'), ('ವಿಶೇಷ ಅಂಶಗಳು', 'Special points'),
 ('ಪ್ರಶ್ನೆಗಳು, ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Questions with Answers and Explanations)', 'Questions with Answers and Explanations'),
 ('ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು (Probable and High-Yielding Practice MCQs)', 'Probable and High-Yielding Practice MCQs'),
 ('if re.fullmatch(r"[A-Za-z]{1,3}", tok): return True      # Dr, No, Rs, Art, vs',
  'if tok in ("Dr","No","Rs","Art","vs","St","Mr","Mrs","Sec","etc","Sr","Jr","Ltd","Co","approx","Vol","Fig"): return True'),
]
for a, c in rep:
    assert a in b, 'missing: ' + a[:40]
    b = b.replace(a, c)
b = b.replace("font-family: 'NL', 'NK', 'Nirmala UI', Arial, sans-serif;", "font-family: 'NL', Arial, sans-serif;")
io.open(os.path.join(work, 'build_book_en.py'), 'w', encoding='utf-8').write(b)

# ---- build3en.py
s = io.open(os.path.join(work, 'build3ec.py'), encoding='utf-8').read()
s = s.replace('os.path.join("eco", "book", ch)', 'os.path.join("eco", "book_en", ch)').replace('"chE%s_ec"', '"chE%s_en"').replace('"build_book_c.py"', '"build_book_en.py"')
assert 'book_en' in s and '_en"' in s and 'build_book_en.py' in s
io.open(os.path.join(work, 'build3en.py'), 'w', encoding='utf-8').write(s)
print('ok')
