import sys, os, re, json, glob, html, subprocess, collections
# usage: finish_gc.py book <out.pdf>   front matter (index + exams table) + all 15 Economy chapters, continuous page numbers
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
mode, out = sys.argv[1], sys.argv[2]
mm = 72 / 25.4
KS = os.environ.get("KEYSUF", "pe")
NCH = int(os.environ.get("NCH", "36"))
CH = []
for n in range(1, 27):
    if n == 17:
        CH.append(("17 (Part 1)", "chP17A_%s" % KS, "Polity_Chapter_17_Part1.pdf")); CH.append(("17 (Part 2)", "chP17B_%s" % KS, "Polity_Chapter_17_Part2.pdf"))
    else:
        CH.append((str(n), "chP%02d_%s" % (n, KS), "Polity_Chapter_%02d.pdf" % n))

def raw(key): return key + "_raw3.pdf"

MODEL = "Model questions"
KAR = "KPSC / KEA / Karnataka exams (KAS, FDA, SDA, RFO, PDO, K-SET, TET etc.)"
RULES = [
    (r"UPSC|IAS|CSE|CIVILSERVICES|UPSCSCRA", "UPSC CSE / IAS"),
    (r"^CDS", "CDS"), (r"^NDA", "NDA"), (r"CAPF", "CAPF"),
    (r"^SSC|SSC(CGL|CHSL|MTS|GD|STENO|CPO|JE)", "SSC"),
    (r"RRB|NTPC|RAILWAY|GROUPD|^ALP|RPF", "RRB"),
    (r"DSSSB", "DSSSB"),
    (r"KVS|NVS|EMRS|NCERT|TGT|PGT|SCHOOLTE|TRE", "KVS / NVS / EMRS / TGT-PGT / teacher recruitment exams"),
    (r"^(KPSC|KAS|KES|FDA|SDA|PDO|RFO|KSET|KARTET|DED|CGS|GTTC|KEA|KMF|KARNATAKA)", KAR),
    (r"^(PSI|PC|CPC|RSI|CAR|DAR|KSP|KSISF)", "KSP"),
    (r"UPPCS|UPPSC|UPRO|UPLOWER|UPUDA|UPLDA|ARO|UPSSSC|^UP", "UPPCS / UPPSC / UP lower subordinate services"),
    (r"BPSC", "BPSC"),
    (r"MPPSC|MPPCS", "MPPSC"),
    (r"^(RAS|RTS|RPSC)|RAJASTHAN", "RAS / RTS"),
    (r"UTTARAKHAND|UTTRAKHAND|UKPSC|UKPCS", "Uttarakhand PSC"),
    (r"JPSC|JHARKHAND", "JPSC"),
    (r"CGPSC|CHHATTISGARH", "CGPSC"),
    (r"HARYANA|HPSC", "Haryana PSC"), (r"WBCS|WESTBENGAL", "WBCS"),
    (r"MANIPUR", "Manipur PSC"), (r"NAGALAND", "Nagaland PSC"),
    (r"EPFO|APFC", "EPFO / APFC"),
]
OTHER = "Other state PSCs and other exams"
FRAG = re.compile(r"^[\d()]*$|^\d{4}\)?(SHIFT|\(?SHIFT)|^(SHIFT|MALE|FEMALE|GS|GEO|SST)|^\d+\)?(SHIFT|MALE|FEMALE|GS|GEO|SST)")
def group(t):
    if t == "Model": return MODEL
    if re.search(r"[ಀ-೿]", t): return KAR
    t2 = re.sub(r"[.\s\-–—_,]+", "", t).upper()
    for rx, g in RULES:
        if re.search(rx, t2): return g
    if FRAG.search(t2) or len(re.sub(r"[^A-Z]", "", t2)) < 3: return None
    return OTHER

meta = {}
for lab, key, fn in CH: meta[key] = json.load(open(key + "_meta.json", encoding="utf-8"))
NAME = {}
for lab, key, fn in CH:
    NAME[key] = re.sub(r"\s+", " ", meta[key]["title"]).strip()
cnt = collections.Counter(); yrs = collections.defaultdict(set)
for key in meta:
    for t in meta[key]["tags"]:
        g = group(t)
        if g is None: continue
        cnt[g] += 1
        yrs[g].update(re.findall(r"\b(19\d\d|20[0-2]\d)\b", t))
small = [g for g in cnt if g not in (OTHER, MODEL) and cnt[g] < 30]
for g in small:
    cnt[OTHER] += cnt.pop(g); yrs[OTHER].update(yrs.pop(g))
rows = [g for g, _ in cnt.most_common() if g not in (OTHER, MODEL)]
order = rows + ([OTHER] if OTHER in cnt else []) + ([MODEL] if MODEL in cnt else [])
def yr(g):
    y = sorted(yrs[g]); return ("%s–%s" % (y[0], y[-1])) if len(y) > 1 else (y[0] if y else "—")
total_q = sum(meta[k]["n"] for k in meta)

def front_html(starts, F):
    css = open("front_c.css", encoding="utf-8").read()
    css += " table.ix td, table.ix th, table.ex td, table.ex th { padding-top:0.5px !important; padding-bottom:0.5px !important; line-height:1.1 !important; } h2 { margin:3px 0 2px 0 !important; } h1 { margin:2px 0 !important; } .sub { margin:1px 0 3px 0 !important; }"
    h = "<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + css + "</style></head><body>"
    h += '<h1>Indian Polity</h1><p class="sub">Chapter-wise Previous Year Questions with Answers and Explanations</p>'
    h += '<h2>Index</h2><table class="ix"><tr><th class="c1">Ch.</th><th>Chapter name</th><th class="c3">Qs</th><th class="c3">Page</th></tr>'
    for (lab, key, fn), st in zip(CH, starts):
        t = re.sub(r"^Chapter\s*\d+\s*[:：]\s*", "", NAME[key])
        h += "<tr><td class='c1'>%s</td><td>%s</td><td class='c3'>%d</td><td class='c3'>%d</td></tr>" % (html.escape(lab), html.escape(t), meta[key]["n"], st)
    h += "<tr class='tot'><td></td><td>Total questions</td><td class='c3'>%d</td><td></td></tr></table>" % total_q
    h += '<h2>Exams whose previous-year questions are covered in this book</h2>'
    half = (len(order) + 1) // 2
    h += '<div class="two">'
    for chunk in (order[:half], order[half:]):
        h += '<table class="ex"><tr><th>Exam</th><th class="c4">Years</th><th class="c4">Qs</th></tr>'
        for g in chunk:
            h += "<tr><td>%s</td><td class='c4'>%s</td><td class='c4'>%d</td></tr>" % (html.escape(g), yr(g) if g != MODEL else "—", cnt[g])
        h += "</table>"
    h += "</div><p class='note'>A question asked in several exams is counted once under each exam.</p>"
    return h + "</body></html>"

def print_front(starts, F):
    open("front.html", "w", encoding="utf-8").write(front_html(starts, F))
    if os.path.exists("front.pdf"): os.remove("front.pdf")
    subprocess.run(["powershell", "-NoProfile", "-File", os.path.join(sp, "printretry.ps1"), "-html", os.path.join(sp, "front.html"), "-out", os.path.join(sp, "front.pdf"), "-tries", "2", "-maxwait", "150"], capture_output=True)
    if not os.path.exists("front.pdf"): raise SystemExit("FRONT PRINT FAILED")
    return len(pymupdf.open("front.pdf"))

import postc
lens = [len(pymupdf.open(raw(k))) + 1 for _, k, _ in CH]      # +1 = full-page photo after each chapter
F = 1
for attempt in range(3):
    starts = []; k = F + 1
    for L in lens: starts.append(k); k += L
    got = print_front(starts, F)
    if got == F: break
    F = got
print("front pages", F, "chapters start", starts)
doc = pymupdf.open("front.pdf"); toc = [[1, "Index", 1]]
for i, p in enumerate(doc): postc.watermark(p); postc.header_footer(p, i + 1)
for (lab, key, fn), st in zip(CH, starts):
    toc.append([1, NAME[key], st])
    d = pymupdf.open(raw(key)); first = len(doc)
    for i, p in enumerate(d):
        postc.watermark(p); postc.header_footer(p, first + i + 1)
    postc.add_end_page(d)
    doc.insert_pdf(d)
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity - chapter-wise PYQ, English (colour edition)"})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages", len(toc), "bookmarks")






