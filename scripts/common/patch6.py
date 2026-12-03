import shutil
shutil.copy("build_book_mk2.py", "build_book_mk3.py")
s = open("build_book_mk3.py", encoding="utf-8").read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old))
    s = s.replace(old, new)

# 1. gutter on the LEFT (binding side), a little more room at the bottom for the footer
rep("margin: 3mm 11mm 3mm 3mm;", "margin: 3mm 3mm 5mm 11mm;")

# 2. mnemonic overlay (new Kannada-friendly mnemonics): MNEM = file with lines "ID | text"
rep("def klabel(s):", r'''MN = {}
_mp = os.environ.get("MNEM", "")
if _mp:
    for _f in _mp.split(os.pathsep):
        if _f and os.path.exists(_f):
            for _ln in open(_f, encoding="utf-8-sig").read().splitlines():
                _p = _ln.split("|", 1)
                if len(_p) == 2 and _p[0].strip() in a_entries and _p[1].strip() and _p[1].strip().upper() != "KEEP":
                    MN[_p[0].strip()] = _p[1].strip()
print("mnemonic overrides:", len(MN))
MNLABEL = "**ನೆನಪಿನ ಸೂತ್ರ (Mnemonic):**"
def fix_tips(qid, tips):
    out = []
    for t in tips:
        if t.startswith("**Mnemonic:**"):
            t = MNLABEL + " " + (MN[qid] if qid in MN else t[len("**Mnemonic:**"):].strip())
        out.append(t)
    return out

def klabel(s):''')
rep('''    wrap = True
    h = ('<div class="ab">' if wrap else '<p class="gap"></p>') + f'<p class="ans">{n}. ಉತ್ತರ: ({a["letter"]}) {inline(a["atxt"])}</p>'
    tips = [t.strip() for t in a["elim"].split(" || ") if t.strip()]''',
'''    wrap = True
    h = ('<div class="ab">' if wrap else '<p class="gap"></p>') + f'<p class="ans">{n}. ಉತ್ತರ: ({a["letter"]}) {inline(a["atxt"])}</p>'
    tips = fix_tips(qid, [t.strip() for t in a["elim"].split(" || ") if t.strip()])''')

# 3. answers follow the questions in the same column flow (no page break, no second header page)
rep('''body.append("</div>")
body.append('<div class="cols pb">')
body.append('<h2 class="part">ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers and Explanations)</h2>')''',
'''body.append('<!--SPLIT-->')
body.append('<h2 class="part ansh">' + html.escape(META["title"].split(":", 1)[-1].strip() if False else META["title"]) + ' &mdash; ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers and Explanations)</h2>')''')
rep('''    else: body.append(render_answer(val))
body.append("</div>")''', '''    else: body.append(render_answer(val))
body.append("</div>")''')
rep("h2.part {{ font-size:10pt; border-bottom:0.8pt solid #000; margin-top:0; }}",
    "h2.part {{ font-size:10pt; border-bottom:0.8pt solid #000; margin-top:0; }}\nh2.ansh {{ margin-top:2.5mm; border:0.8pt solid #000; background:#000; color:#fff; padding:0.5mm 1mm; font-size:9pt; }}")

# 4. dumps: chapter meta for the index, and mnemonic work files
s += r'''
import json
_alltags = []
for _i in ids:
    for _t in norm_tags(q_entries[_i]["tags"]).split(" / "):
        if _t.strip(): _alltags.append(_t.strip())
_dj = os.environ.get("DUMPJSON", "")
if _dj:
    json.dump({"title": META["title"], "n": len(ids), "see": len(SEE), "removed": len(REMOVED), "tags": _alltags}, open(_dj, "w", encoding="utf-8"), ensure_ascii=False)
_dm = os.environ.get("DUMPMN", "")
if _dm:
    with open(_dm, "w", encoding="utf-8") as f:
        c = 0
        for _i in ids:
            if _i in SEE: continue
            tips = [t.strip() for t in a_entries[_i]["elim"].split(" || ") if t.strip()]
            mn = [t for t in tips if t.startswith("**Mnemonic:**")]
            if not mn: continue
            q = q_entries[_i]
            f.write("=== %s | Q%d\n" % (_i, num[_i]))
            f.write("Q: " + q["stem"] + "\n")
            for ln in q["lines"]: f.write("   " + ln + "\n")
            f.write("ANSWER: (%s) %s\n" % (a_entries[_i]["letter"], a_entries[_i]["atxt"]))
            f.write("CORE: " + re.sub(r"\s+", " ", a_entries[_i]["core"])[:700] + "\n")
            f.write("OLD_MNEMONIC: " + mn[0][len("**Mnemonic:**"):].strip() + "\n\n")
            c += 1
    print("mnemonic dump:", c)
'''
open("build_book_mk3.py", "w", encoding="utf-8").write(s)
print("patched")
