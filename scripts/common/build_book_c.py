import re, sys, os, html, subprocess
parts = sys.argv[1]; out_html = sys.argv[2]
PAGE_W = sys.argv[3] if len(sys.argv) > 3 else "197.6mm"
PAGE_H = sys.argv[4] if len(sys.argv) > 4 else "279.4mm"

def rd(n):
    with open(os.path.join(parts, n), encoding="utf-8-sig") as f: return f.read()

import glob as _glob
def lst(prefix):
    return sorted(os.path.basename(p) for p in _glob.glob(os.path.join(parts, prefix + "*.md")))
qtext = "".join(rd(n) for n in lst("q_"))
atext = "".join(rd(n) for n in lst("a_")) + "".join(rd(n) for n in lst("ax_"))
ptext = "".join(rd(n) for n in lst("points_"))
ttext = (rd("tables.md") if os.path.exists(os.path.join(parts, "tables.md")) else "") + "\n" + "\n".join(rd(n) for n in lst("extras_"))
META = {"title": "Chapter", "sub": "", "doctitle": "Polity"}
if os.path.exists(os.path.join(parts, "meta.txt")):
    for ln in rd("meta.txt").splitlines():
        if "=" in ln:
            k, v = ln.split("=", 1); META[k.strip()] = v.strip()
if os.environ.get("INLINE") == "1":
    META["sub"] = META["sub"].replace("ಎಲ್ಲ ಪ್ರಶ್ನೆಗಳ ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳನ್ನು ಪ್ರಶ್ನೆಗಳ ವಿಭಾಗದ ನಂತರ ನೀಡಲಾಗಿದೆ.", "ಪ್ರತಿ ಪ್ರಶ್ನೆಯ ಕೆಳಗೇ ಅದರ ಉತ್ತರ ಮತ್ತು ವಿವರಣೆಯನ್ನು ನೀಡಲಾಗಿದೆ.")

# ---------- order & numbering ----------
ids = []
for m in re.finditer(r"\*\*Q\{\{([A-Z0-9]+)\}\}\.\*\*", qtext):
    if m.group(1) not in ids: ids.append(m.group(1))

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
_nd = os.environ.get("NUMDROP", "")   # optional: file of question ids to omit; remaining questions keep their original numbers
DROP = set()
if _nd and os.path.exists(_nd):
    DROP = {l.strip() for l in open(_nd, encoding="utf-8-sig") if l.strip()}
    ids = [i for i in ids if i not in DROP]
    print("numdrop: omitted", len(DROP))

def inline(s):
    """markdown-ish inline to html: escape, **bold**, !!red!!, Q{{ID}} refs"""
    s = html.escape(s, quote=False)
    s = re.sub(r"Q\{\{([A-Z0-9]+)\}\}", lambda m: "Q" + str(num[REF(m.group(1))]), s)
    s = re.sub(r"!!(.+?)!!", r'<span class="r">\1</span>', s)
    s = re.sub(r"\*\*(Elimination:|Special point:|Mnemonic:|ನೆನಪಿನ ಸೂತ್ರ \(Mnemonic\):)\*\*", r'<b class="lb">\1</b>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s

# ---------- questions ----------
q_entries = {}   # id -> dict(stem, tags, lines)
q_sequence = []  # list of ("h", text) or ("q", id)
cur = None
for line in qtext.splitlines():
    if line.startswith("### "):
        q_sequence.append(("h2", line[4:].strip())); cur = None; continue
    if line.startswith("## "):
        q_sequence.append(("h2", line[3:].strip())); cur = None; continue
    m = re.match(r"\*\*Q\{\{([A-Z0-9]+)\}\}\.\*\*\s*(.*)$", line)
    if m:
        qid = m.group(1); rest = m.group(2)
        tm = re.search(r"\*\*\[(.+?)\]\*\*\s*$", rest)
        tags = tm.group(1) if tm else ""
        stem = rest[:tm.start()].strip() if tm else rest.strip()
        q_entries[qid] = {"stem": stem, "tags": tags, "lines": []}
        if qid not in REMOVED and qid not in DROP: q_sequence.append(("q", qid))
        cur = qid; continue
    if cur and line.strip():
        q_entries[cur]["lines"].append(line.strip())
if DROP:   # drop section headings left with no questions
    _qs = []
    for _k, (_kind, _val) in enumerate(q_sequence):
        if _kind == "h2":
            _nx = next((x for x in q_sequence[_k + 1:] if True), None)
            if _nx is None or _nx[0] == "h2": continue
        _qs.append((_kind, _val))
    q_sequence = _qs

# ---------- answers ----------
a_entries = {}
blocks = re.split(r"(?m)^(?=\*\*Q\{\{[A-Z0-9]+\}\}\. Correct Answer)", atext)
for b in blocks:
    m = re.match(r"\*\*Q\{\{([A-Z0-9]+)\}\}\. Correct Answer: \(([A-E])\)\s*(.*?)\*\*\s*\n", b)
    if not m: continue
    qid, letter, atxt = m.group(1), m.group(2), m.group(3)
    body = b[m.end():]
    def grab(label):
        mm = re.search(r"\*\*" + re.escape(label) + r":\*\*\s*(.*?)(?=\n\*\*[A-Z][^*]+:\*\*|\n#{2,3} |\Z)", body, re.S)
        return mm.group(1).strip() if mm else ""
    core = grab("Core Concept (Deep Dive)")
    elim = grab("Option Elimination & Logic Trick")
    a_entries[qid] = {"letter": letter.lower(), "atxt": atxt, "core": core, "elim": elim}

# ---------- points ----------
points = {}
for sec in re.split(r"(?m)^## ", ptext):
    sec = sec.strip()
    if not sec: continue
    qid, _, rest = sec.partition("\n")
    qid = qid.strip()
    imp, sp = [], []; target = imp
    for ln in rest.splitlines():
        if ln.strip() == "SP:": target = sp; continue
        if ln.startswith("- "): target.append(ln[2:].strip())
    points[qid] = {"imp": imp, "sp": sp}

# ---------- extra explanation paragraphs ----------
extra = {}
for n_ in lst("extra_"):
    for sec in re.split(r"(?m)^## ", rd(n_)):
        sec = sec.strip()
        if not sec: continue
        qid, _, rest = sec.partition("\n")
        extra[qid.strip()] = [p.strip() for p in re.split(r"\n\s*\n", rest) if p.strip()]

# ---------- tables and mind maps ----------
tables = {}
for sec in re.split(r"(?m)^## after=", ttext):
    sec = sec.strip()
    if not sec: continue
    qid, _, rest = sec.partition("\n")
    title = ""; rows = []; center = None; branches = []
    for ln in rest.splitlines():
        if ln.startswith("### "): title = ln[4:].strip()
        elif ln.startswith("@mindmap"): center = ln[len("@mindmap"):].strip()
        elif center is not None and ln.startswith("- "):
            lab, _, leaves = ln[2:].partition(":")
            branches.append((lab.strip(), [x.strip() for x in leaves.split(";") if x.strip()]))
        elif ln.startswith("|") and not re.match(r"^\|\s*-", ln):
            rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    if center is not None:
        h = '<div class="tbl mm"><p class="tt">' + inline(title) + '</p><div class="mmc">' + inline(center) + '</div>'
        for lab, leaves in branches:
            h += '<div class="mmb"><span class="mmk"></span><span class="mmt"><span class="mml">' + inline(lab) + '</span> ' + "; ".join(inline(x) for x in leaves) + '</span></div>'
        h += "</div>"
    else:
        h = '<div class="tbl"><p class="tt">' + inline(title) + '</p><table>'
        for i, r in enumerate(rows):
            tag = "th" if i == 0 else "td"
            h += "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in r) + "</tr>"
        h += "</table></div>"
    tables[qid.strip()] = tables.get(qid.strip(), "") + h
for _i in sorted(REMOVED):
    _k = REF(_i)
    if _i in q_entries and _k in q_entries and q_entries[_i]["tags"]:
        q_entries[_k]["tags"] = (q_entries[_k]["tags"] + " / " + q_entries[_i]["tags"]).strip(" /")
    if _i in tables:
        _t = tables.pop(_i)
        if _k not in tables: tables[_k] = _t
print("table/mindmap blocks for", len(tables), "questions; unknown ids:", [k for k in tables if k not in ids])

# ---------- checks ----------
missing = [i for i in ids if i not in a_entries]
nopts = [i for i in ids if i not in points]
if missing: raise SystemExit("no answer for " + str(missing))
for i in nopts: points[i] = {"imp": [], "sp": []}
extra_a = [i for i in a_entries if i not in ids and i not in REMOVED and i not in DROP]
if extra_a: print("WARNING answers without question:", extra_a)
if nopts: print("entries without points:", len(nopts))

def norm_tags(tags):
    parts_ = [t.strip() for t in tags.split("/")]
    outl = []
    for t in parts_:
        if t in ("PW OnlyIAS Model", "Arihant GS") or t.startswith("Probable"):
            t = "Model"
        elif t == "SSC (Pinnacle)":
            t = "SSC"
        elif t == "Brahmastra (KPSC)":
            t = "KPSC"
        if t not in outl: outl.append(t)
    # a real exam tag makes the "Model" label redundant
    if len(outl) > 1 and "Model" in outl: outl.remove("Model")
    outl = ["ಮಾದರಿ" if t == "Model" else t for t in outl]
    return " / ".join(outl)

def split_options(line):
    # "(A) x  (B) y" -> ["(a) x", "(b) y"]
    parts_ = re.split(r"\s*(?=\([A-E]\)\s)", line)
    outl = []
    for p in parts_:
        p = p.strip()
        if not p: continue
        p = re.sub(r"^\(([A-E])\)", lambda m: "(" + m.group(1).lower() + ")", p)
        outl.append(p)
    return outl

def render_question(qid):
    q = q_entries[qid]
    n = num[qid]
    h = f'<div class="qb"><p class="q"><b>{n}.</b> {inline(q["stem"])} <span class="tag">[{inline(norm_tags(q["tags"]))}]</span></p>'
    opts = []
    def flush():
        nonlocal h, opts
        if opts:
            longest = max(len(re.sub(r"\*\*|!!", "", o)) for o in opts)
            cls = "opw" if longest > 26 else "opn"
            h += '<p class="opr">' + "".join(f'<span class="{cls}">{inline(o)}</span>' for o in opts) + '</p>'
            opts = []
    for ln in q["lines"]:
        if re.match(r"^\([A-E]\)\s", ln):
            opts.extend(split_options(ln))
        else:
            flush()
            if re.match(r"^(\d{1,2}[.)]|\(?[ivxIVX]{1,4}[.)]|[A-Ea-e][.)]|\([a-eivx0-9]{1,4}\))\s", ln):
                h += f'<p class="st">{inline(ln)}</p>'
            else:
                h += f'<p class="st0">{inline(ln)}</p>'
    flush()
    h += "</div>"
    return h

MN = {}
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

def klabel(s):
    return s   # labels stay in English: Mnemonic, Elimination, Special point

_INIT = re.compile(r"^(?:[ಅ-ಔ]|[ಕ-ಹ][ಾ-ೌ]?)(?:[ಕ-ಹ]್|ಂ)?$")
def _is_abbr(tok):
    tok = re.sub(r"[*()\[\]'\"‘’“”]", "", tok)
    tok = tok.split(".")[-1]
    if not tok: return True
    if _INIT.match(tok): return True
    if re.fullmatch(r"[A-Za-z]{1,3}", tok): return True      # Dr, No, Rs, Art, vs
    if re.fullmatch(r"\d{1,2}", tok): return True            # list numbers like 1.
    return False
def split_sents(p):
    out = []; start = 0
    for m in re.finditer(r"[.?!।](?:\*\*|\)|['’”])*\s+(?=\S)", p):
        toks = re.findall(r"\S+$", p[start:m.start()])
        if toks and _is_abbr(toks[0]) and p[m.start()] == ".": continue
        out.append(p[start:m.end()].strip()); start = m.end()
    rest = p[start:].strip()
    if rest: out.append(rest)
    return out
BUL_MIN_LEN = int(os.environ.get("BUL_MIN_LEN", "300"))
def para_html(para):
    para = para.strip()
    if os.environ.get("NOBULLETS") == "1": return f"<p>{inline(para)}</p>"
    if "\n" in para: return f"<p>{inline(para)}</p>"
    ss = split_sents(para)
    if len(ss) >= 3 and len(para) >= BUL_MIN_LEN:
        lead = ""
        if ss[0].rstrip().endswith(":") and len(ss[0]) < 140:
            lead = f"<p>{inline(ss[0])}</p>"; ss = ss[1:]
        return lead + '<ul class="bl">' + "".join(f"<li>{inline(x)}</li>" for x in ss) + "</ul>"
    return f"<p>{inline(para)}</p>"

SEE_TXT = "ವಿವರಣೆಗಾಗಿ ಪ್ರಶ್ನೆ %d ನೋಡಿ (See Q. %d)"
def render_answer(qid):
    a = a_entries[qid]; p = points[qid]; n = num[qid]
    if qid in SEE:
        h = f'<div class="ab"><p class="ans">{n}. ಉತ್ತರ: ({a["letter"]}) {inline(a["atxt"])}</p>'
        for t in [t.strip() for t in a["elim"].split(" || ") if t.strip()]:
            if t.startswith("**Elimination:**"): h += f'<p class="el">{klabel(inline(t))}</p>'
        h += '<p class="see">' + (SEE_TXT % (num[SEE[qid]], num[SEE[qid]])) + '</p></div>'
        if qid in tables: h += tables[qid]
        return h
    wrap = True
    h = ('<div class="ab">' if wrap else '<p class="gap"></p>') + f'<p class="ans">{n}. ಉತ್ತರ: ({a["letter"]}) {inline(a["atxt"])}</p>'
    tips = fix_tips(qid, [t.strip() for t in a["elim"].split(" || ") if t.strip()])
    for t in tips:
        if t.startswith("**Elimination:**"): h += f'<p class="el">{klabel(inline(t))}</p>'
    h += '<p class="vv">ವಿವರಣೆ:</p>'
    for para in re.split(r"\n\s*\n", a["core"]):
        if para.strip(): h += para_html(para)
    for para in extra.get(qid, []):
        h += para_html(para)
    if a["elim"]:
        for t in tips:
            if not t.startswith("**Elimination:**"): h += f'<p>{klabel(inline(t))}</p>'
    if p["imp"]:
        h += '<p class="h r">ಪ್ರಮುಖ ಅಂಶಗಳು</p><ul>' + "".join(f"<li>{inline(x)}</li>" for x in p["imp"]) + "</ul>"
    if p["sp"]:
        h += '<p class="h">ವಿಶೇಷ ಅಂಶಗಳು</p><ul>' + "".join(f"<li>{inline(x)}</li>" for x in p["sp"]) + "</ul>"
    if wrap: h += "</div>"
    if qid in tables: h += tables[qid]
    return h

FDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts").replace("\\", "/")
CSS = f"""
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-Regular.ttf"); font-weight:400; }}
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-Bold.ttf"); font-weight:700; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-Regular.ttf"); font-weight:400; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-Bold.ttf"); font-weight:700; }}
@page {{ size: {PAGE_W} {PAGE_H}; margin: 7mm 3mm 5mm 11mm; }}
html, body {{ margin:0; padding:0; }}
* {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
b, strong, th {{ font-weight:700; }}
b, strong {{ color:#c00000; }}
body {{ font-family: 'NL', 'NK', 'Nirmala UI', Arial, sans-serif; font-weight:600; font-size:7.4pt; line-height:1.26; color:#000; }}
h1 {{ font-size:11.5pt; margin:0 0 1.4mm 0; padding:1.4mm 2.4mm 0.6mm 2.4mm; column-span:all; color:#ffd60a; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); border-radius:1.6mm 1.6mm 0 0; }}
.sub {{ font-size:7pt; margin:-1.4mm 0 1.8mm 0; padding:0.4mm 2.4mm 1.4mm 2.4mm; column-span:all; color:#ecfdf5; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); border-radius:0 0 1.6mm 1.6mm; }}
.cols {{ column-count:3; column-gap:4mm; column-rule:0.5pt solid #6ee7b7; column-fill:auto; }}
h2 {{ font-size:8.6pt; margin:2mm 0 0.8mm 0; padding-bottom:0.3mm; border-bottom:0.7pt solid #10b981; color:#065f46; break-after:avoid; }}
p {{ margin:0 0 0.45mm 0; text-align:left; }}
p, li, td, th, h2, .mmt, .mmc {{ overflow-wrap:anywhere; }}
.qb {{ break-inside:avoid; margin-top:1.1mm; border-left:0.9mm solid #10b981; padding-left:1mm; {"break-after:avoid;" if os.environ.get("INLINE") == "1" else ""} }}
.ab {{ margin-top:1.6mm; border:0.6pt solid #065f46; background:rgba(240,253,244,0.55); padding:0.6mm 0.9mm 0.4mm 0.9mm; box-decoration-break:clone; -webkit-box-decoration-break:clone; border-radius:0.8mm; }}
.gap {{ margin-top:1.6mm; }}
.pb {{ break-before:page; }}
h2.part {{ font-size:10pt; border-bottom:0.8pt solid #10b981; margin-top:0; }}
h2.ansh {{ margin-top:2.5mm; border:0.8pt solid #3b3893; background:#3b3893; color:#ffd60a; padding:0.5mm 1mm; font-size:9pt; }}
.q {{ font-size:8pt; font-weight:700; color:#065f46; }}
.q b, th b, .tt b, .mml b, .mmc b {{ color:#065f46; }}
.tag {{ font-weight:600; font-size:6.6pt; color:#3b4252; }}
.opr {{ margin:0 0 0.3mm 3.2mm; font-size:7.5pt; line-height:1.32; color:#000; }}
.opn {{ display:inline-block; width:48%; vertical-align:top; }}
.opw {{ display:block; text-indent:-3.2mm; margin-left:3.2mm; }}
.op, .st {{ font-size:7.5pt; margin-left:3.2mm; text-indent:-3.2mm; margin-bottom:0.3mm; color:#000; }}
.st0 {{ font-size:7.5pt; color:#000; }}
.ans {{ font-weight:700; font-size:7.6pt; margin:-0.6mm -0.9mm 0.6mm -0.9mm; padding:0.4mm 0.9mm; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); color:#fff; border-radius:0.8mm 0.8mm 0 0; }}
.ans b, .ans .r {{ color:#fff; }}
.h b {{ color:#ffd60a; }}
.see b, .vv b, .tt b {{ color:inherit; }}
.vv {{ font-weight:700; font-size:7.4pt; margin:0.5mm 0 0.2mm 0; break-after:avoid; color:#065f46; }}
.h {{ font-weight:700; font-size:7.2pt; margin-top:0.8mm; break-after:avoid; background:#3b3893; color:#ffd60a; text-align:center; padding:0.2mm 0; border-radius:0.6mm; }}
.h.r {{ color:#ffd60a; background:#3b3893; }}
.r {{ color:#c00000; font-weight:700; }}
ul {{ margin:0 0 0.4mm 3.2mm; padding:0; }}
li {{ margin:0; }}
ul.bl {{ margin:0 0 0.5mm 3.4mm; }}
ul.bl li {{ margin:0 0 0.25mm 0; }}
li::marker {{ color:#047857; }}
b.lb {{ color:#047857 !important; }}
.tbl {{ break-inside:avoid; margin:1mm 0 1.2mm 0; }}
.tt {{ font-weight:700; font-size:7pt; margin-bottom:0.3mm; color:#065f46; }}
table {{ border-collapse:collapse; width:100%; font-size:6.5pt; line-height:1.3; table-layout:fixed; }}
th, td {{ border:0.3pt solid #6ee7b7; padding:0.3mm 0.6mm; vertical-align:top; text-align:left; background:rgba(255,255,255,0.35); }}
th {{ font-weight:700; background:#d1fae5; color:#065f46; }}
.el {{ margin-top:0.3mm; }}
.see {{ margin-top:0.5mm; font-weight:700; border-top:0.4pt dashed #047857; padding-top:0.3mm; color:#065f46; }}
.mm {{ font-size:6.7pt; line-height:1.45; }}
.mmc {{ border:0.6pt solid #047857; background:#d1fae5; color:#065f46; border-radius:1.2mm; text-align:center; font-weight:700; padding:0.4mm 1mm; margin:0.3mm 5mm 0 5mm; font-size:6.9pt; }}
.mmb {{ margin-left:7mm; border-left:0.5pt solid #047857; padding:0.6mm 0 0.2mm 0; display:flex; align-items:flex-start; }}
.mmk {{ flex:0 0 2.2mm; border-top:0.5pt solid #047857; margin-top:1.3mm; margin-right:0.7mm; }}
.mmt {{ flex:1 1 auto; }}
.mml {{ font-weight:700; border:0.4pt solid #047857; background:#ecfdf5; color:#065f46; border-radius:0.8mm; padding:0 0.8mm; }}
"""

body = []
body.append('<h1>' + html.escape(META["title"]) + '</h1>')
body.append('<p class="sub">' + html.escape(META["sub"]) + '</p>')
def htitle(t):
    return "ಸಂಭವನೀಯ ಮತ್ತು ಹೆಚ್ಚು ಉಪಯುಕ್ತ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು (Probable and High-Yielding Practice MCQs)" if (t.startswith("PART 1B") or "1B" in t[:12]) else t
body.append('<div class="cols">')
if os.environ.get("INLINE") == "1":
    # layout B: every question is followed immediately by its own answer and explanation
    body.append('<h2 class="part">ಪ್ರಶ್ನೆಗಳು, ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Questions with Answers and Explanations)</h2>')
    for kind, val in q_sequence:
        if kind == "h2": body.append(f"<h2>{inline(htitle(val))}</h2>")
        else:
            body.append(render_question(val)); body.append(render_answer(val))
else:
    body.append('<h2 class="part">ಪ್ರಶ್ನೆಗಳು (Questions)</h2>')
    for kind, val in q_sequence:
        if kind == "h2": body.append(f"<h2>{inline(htitle(val))}</h2>")
        else: body.append(render_question(val))
    body.append('<!--SPLIT-->')
    body.append('<h2 class="part ansh">' + html.escape(META["title"].split(":", 1)[-1].strip() if False else META["title"]) + ' &mdash; ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers and Explanations)</h2>')
    for kind, val in q_sequence:
        if kind == "h2": body.append(f"<h2>{inline(htitle(val))}</h2>")
        else: body.append(render_answer(val))
body.append("</div>")
doc = "<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + html.escape(META["doctitle"]) + "</title><style>" + CSS + "</style></head><body>" + "\n".join(body) + "</body></html>"
with open(out_html, "w", encoding="utf-8") as f: f.write(doc)
print("entries", len(ids), "html chars", len(doc))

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
            f.write("CORE: " + re.sub(r"\s+", " ", a_entries[_i]["core"])[:260] + "\n")
            f.write("OLD_MNEMONIC: " + mn[0][len("**Mnemonic:**"):].strip() + "\n\n")
            c += 1
    print("mnemonic dump:", c)

