s = open("build_book_mk2.py", encoding="utf-8").read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old))
    s = s.replace(old, new)

rep("num = {i: k+1 for k, i in enumerate(ids)}\n", r'''
# ---------- duplicate handling (REMOVE / SEE) ----------
DD = {}
_spec = os.environ.get("DEDUP", "")
if _spec and os.path.exists(_spec):
    for _ln in open(_spec, encoding="utf-8-sig").read().splitlines():
        _p = [x.strip() for x in _ln.split("|")]
        if len(_p) >= 3 and _p[0] in ("REMOVE", "SEE") and _p[1] in ids and _p[2] in ids and _p[1] != _p[2] and _p[1] not in DD:
            DD[_p[1]] = (_p[0], _p[2])
def _final(i, kinds=("REMOVE", "SEE")):
    seen = set()
    while i in DD and DD[i][0] in kinds and i not in seen:
        seen.add(i); i = DD[i][1]
    return i
REMOVED = {i for i in DD if DD[i][0] == "REMOVE"}
for _i in list(DD):
    if DD[_i][0] == "SEE":
        _t = _final(_i)
        if _t == _i or _t in REMOVED: del DD[_i]
        else: DD[_i] = ("SEE", _t)
REMOVED = {i for i in DD if DD[i][0] == "REMOVE"}
def REF(i): return _final(i, ("REMOVE",)) if i in REMOVED else i
SEE = {i: DD[i][1] for i in DD if DD[i][0] == "SEE"}
print("dedup: removed", len(REMOVED), "see", len(SEE))
ids = [i for i in ids if i not in REMOVED]
num = {i: k+1 for k, i in enumerate(ids)}
''')

rep('lambda m: "Q" + str(num[m.group(1)])', 'lambda m: "Q" + str(num[REF(m.group(1))])')

rep('        q_sequence.append(("q", qid)); cur = qid; continue',
    '        if qid not in REMOVED: q_sequence.append(("q", qid))\n        cur = qid; continue')

rep('print("table/mindmap blocks for"', r'''for _i in sorted(REMOVED):
    _k = REF(_i)
    if _i in q_entries and _k in q_entries and q_entries[_i]["tags"]:
        q_entries[_k]["tags"] = (q_entries[_k]["tags"] + " / " + q_entries[_i]["tags"]).strip(" /")
    if _i in tables:
        _t = tables.pop(_i)
        if _k not in tables: tables[_k] = _t
print("table/mindmap blocks for"''')

rep('extra_a = [i for i in a_entries if i not in ids]',
    'extra_a = [i for i in a_entries if i not in ids and i not in REMOVED]')

rep("def render_answer(qid):\n    a = a_entries[qid]; p = points[qid]; n = num[qid]\n", r'''SEE_TXT = "ವಿವರಣೆಗಾಗಿ ಪ್ರಶ್ನೆ %d ನೋಡಿ (See Q. %d)"
def render_answer(qid):
    a = a_entries[qid]; p = points[qid]; n = num[qid]
    if qid in SEE:
        h = f'<div class="ab"><p class="ans">{n}. ಉತ್ತರ: ({a["letter"]}) {inline(a["atxt"])}</p>'
        for t in [t.strip() for t in a["elim"].split(" || ") if t.strip()]:
            if t.startswith("**Elimination:**"): h += f'<p class="el">{klabel(inline(t))}</p>'
        h += '<p class="see">' + (SEE_TXT % (num[SEE[qid]], num[SEE[qid]])) + '</p></div>'
        if qid in tables: h += tables[qid]
        return h
''')

rep(".el {{ margin-top:0.3mm; }}",
    ".el {{ margin-top:0.3mm; }}\n.see {{ margin-top:0.5mm; font-weight:700; border-top:0.4pt dashed #000; padding-top:0.3mm; }}")

open("build_book_mk2.py", "w", encoding="utf-8").write(s)
print("patched")
