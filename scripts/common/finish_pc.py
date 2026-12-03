import sys, os, re, json, glob, html, subprocess, collections
# usage: finish.py book <out.pdf>        front matter (index + exams table) + all chapters, continuous page numbers
#        finish.py chapters <outdir>     one pdf per chapter, own page numbers (footer: MAHESH PYQ centre, number right)
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
mode, out = sys.argv[1], sys.argv[2]
mm = 72 / 25.4
CH = []   # (number label, key, delivered file name)
for n in range(1, 27):
    if n == 17:
        CH.append(("17 (ಭಾಗ 1)", "ch17a_kc", "Polity_Chapter_17_Part1_Kannada.pdf")); CH.append(("17 (ಭಾಗ 2)", "ch17b_kc", "Polity_Chapter_17_Part2_Kannada.pdf"))
    else:
        CH.append((str(n), "ch%02d_kc" % n, "Polity_Chapter_%02d_Kannada.pdf" % n))

def stamp(page, num):
    w, h = page.rect.width, page.rect.height
    fs = 7.0; y = h - 1.9 * mm
    t = "MAHESH PYQ"; tw = pymupdf.get_text_length(t, fontname="hebo", fontsize=fs)
    cx = (11 * mm + w - 3 * mm) / 2
    page.insert_text((cx - tw / 2, y), t, fontsize=fs, fontname="hebo", color=(0, 0, 0))
    s = str(num); sw = pymupdf.get_text_length(s, fontname="hebo", fontsize=7.5)
    page.insert_text((w - 3 * mm - sw, y), s, fontsize=7.5, fontname="hebo", color=(0, 0, 0))

def raw(key): return key + "_raw3.pdf"

if mode == "chapters":
    os.makedirs(out, exist_ok=True)
    for lab, key, fn in CH:
        d = pymupdf.open(raw(key))
        for i, p in enumerate(d): stamp(p, i + 1)
        d.set_metadata({"title": "Indian Polity: " + fn.replace(".pdf", "")})
        d.save(os.path.join(out, fn), garbage=3, deflate=True); print(fn, len(d))
    sys.exit(0)

# ---------------- exam grouping ----------------
RULES = [
    (r"^ಮಾದರಿ$", "ಮಾದರಿ ಪ್ರಶ್ನೆಗಳು (Model questions)"),
    (r"^UPSC CSE|^UPSC \d|^UPSC$", "UPSC CSE (ನಾಗರಿಕ ಸೇವಾ ಪರೀಕ್ಷೆ)"),
    (r"^CDS", "CDS"), (r"^NDA", "NDA"), (r"^CAPF", "CAPF"),
    (r"^SSC", "SSC (CGL, CHSL, Stenographer ಇತ್ಯಾದಿ)"),
    (r"^RRB", "RRB (ರೈಲ್ವೆ ನೇಮಕಾತಿ)"),
    (r"^KPSC|^Karnataka PSC", "KPSC (KAS, FDA, SDA, Group B/C, ACF, RFO ಇತ್ಯಾದಿ)"),
    (r"^KSP|^KSISF", "KSP (PSI, PC, CAR/DAR, KSRP, KSISF, RSI ಇತ್ಯಾದಿ)"),
    (r"Free Coaching|^KEA", "KEA (PDO, SDA, FDA ಮತ್ತು ಉಚಿತ ತರಬೇತಿ ಪ್ರವೇಶ ಪರೀಕ್ಷೆ)"),
    (r"^(Karnataka TET|KMF|KCC|APEX|BMTC|KES|GTTC|KRIDL|KUWSDB|Taluk|Taluku|Morarji|Cooperative|Sericulture|WRD|PWD)", "ಇತರ ಕರ್ನಾಟಕ ಪರೀಕ್ಷೆಗಳು (TET, KMF, BMTC, ಬ್ಯಾಂಕ್ ಇತ್ಯಾದಿ)"),
    (r"^(UPPCS|UPPSC|UP |UPUDA)", "UPPCS / UPPSC (ಉತ್ತರ ಪ್ರದೇಶ)"),
    (r"BPSC", "BPSC (ಬಿಹಾರ)"),
    (r"^(MPPSC|MPPCS)", "MPPSC (ಮಧ್ಯ ಪ್ರದೇಶ)"),
    (r"^(Maharashtra|MH PSC|MPSC)", "Maharashtra PSC"),
    (r"^TNPSC", "TNPSC (ತಮಿಳುನಾಡು)"), (r"^TSPSC", "TSPSC (ತೆಲಂಗಾಣ)"),
    (r"^(RAS|RPSC)", "RAS / RPSC (ರಾಜಸ್ಥಾನ)"),
    (r"^(CGPSC|Chhattisgarh)", "CGPSC (ಛತ್ತೀಸ್‌ಗಢ)"),
    (r"^(Himachal|HPPSC)", "Himachal PSC"), (r"^Gujarat", "Gujarat PSC"),
    (r"^(Assam|APSC)", "Assam PSC"), (r"^OPSC", "OPSC (ಒಡಿಶಾ)"),
    (r"^APPSC", "APPSC (ಆಂಧ್ರ ಪ್ರದೇಶ)"), (r"^J&K", "J&K PSC"),
    (r"^Manipur", "Manipur PSC"), (r"^WBCS", "WBCS (ಪಶ್ಚಿಮ ಬಂಗಾಳ)"),
    (r"^Punjab", "Punjab PSC"), (r"^Haryana", "Haryana PSC"),
    (r"^(Uttarakhand|UK |UKPSC)", "Uttarakhand PSC"), (r"^Nagaland", "Nagaland PSC"),
    (r"^Mizoram", "Mizoram PSC"), (r"^Tripura", "Tripura PSC"),
    (r"^(JPSC|Jharkhand)", "JPSC (ಜಾರ್ಖಂಡ್)"),
]
OTHER = "ಇತರ ರಾಜ್ಯ PSC ಮತ್ತು ಇತರ ಪರೀಕ್ಷೆಗಳು (Other state PSCs and exams)"
def group(t):
    for rx, g in RULES:
        if re.search(rx, t): return g
    return OTHER

meta = {}
for lab, key, fn in CH: meta[key] = json.load(open(key + "_meta.json", encoding="utf-8"))
NAME = {}
for lab, key, fn in CH:
    t = re.sub(r"\s+", " ", meta[key]["title"]).strip()
    if "ಭಾಗ" in lab and "ಭಾಗ" not in t and "Part" not in t: t += " " + lab[lab.index("("):]
    NAME[key] = t
cnt = collections.Counter(); yrs = collections.defaultdict(set)
for key in meta:
    for t in meta[key]["tags"]:
        g = group(t); cnt[g] += 1
        yrs[g].update(re.findall(r"\b(19\d\d|20[0-2]\d)\b", t))
small = [g for g in cnt if g != OTHER and g not in [r[1] for r in RULES[:1]] and cnt[g] < 30]
for g in small:
    cnt[OTHER] += cnt.pop(g); yrs[OTHER].update(yrs.pop(g))
rows = [g for g, _ in cnt.most_common() if g != OTHER and not g.startswith("ಮಾದರಿ")]
model = [g for g in cnt if g.startswith("ಮಾದರಿ")]
order = rows + ([OTHER] if OTHER in cnt else []) + model
def yr(g):
    y = sorted(yrs[g]); return ("%s–%s" % (y[0], y[-1])) if len(y) > 1 else (y[0] if y else "—")
total_q = sum(meta[k]["n"] for k in meta)

def front_html(starts, F):
    css = open("front_c.css", encoding="utf-8").read()
    h = "<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + css + "</style></head><body>"
    h += '<h1>ಭಾರತೀಯ ರಾಜ್ಯಶಾಸ್ತ್ರ (Indian Polity)</h1><p class="sub">ಅಧ್ಯಾಯವಾರು ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳು, ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Chapter-wise Previous Year Questions with Answers and Explanations)</p>'
    h += '<h2>ವಿಷಯ ಸೂಚಿ (Index)</h2><table class="ix"><tr><th class="c1">ಅಧ್ಯಾಯ<br>(Ch.)</th><th>ಅಧ್ಯಾಯದ ಹೆಸರು (Chapter name)</th><th class="c3">ಪ್ರಶ್ನೆಗಳು<br>(Qs)</th><th class="c3">ಪುಟ<br>(Page)</th></tr>'
    for (lab, key, fn), st in zip(CH, starts):
        t = re.sub(r"^ಅಧ್ಯಾಯ\s*\d+\s*[:：]\s*", "", NAME[key])
        h +="<tr><td class='c1'>%s</td><td>%s</td><td class='c3'>%d</td><td class='c3'>%d</td></tr>" % (html.escape(lab), html.escape(t), meta[key]["n"], st)
    h += "<tr class='tot'><td></td><td>ಒಟ್ಟು ಪ್ರಶ್ನೆಗಳು (Total questions)</td><td class='c3'>%d</td><td></td></tr></table>" % total_q
    h += '<h2>ಈ ಪುಸ್ತಕದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ಪರೀಕ್ಷೆಗಳ ಹಿಂದಿನ ವರ್ಷದ ಪ್ರಶ್ನೆಗಳು (Exams whose PYQs are covered in this book)</h2>'
    half = (len(order) + 1) // 2
    h += '<div class="two">'
    for chunk in (order[:half], order[half:]):
        h += '<table class="ex"><tr><th>ಪರೀಕ್ಷೆ (Exam)</th><th class="c4">ವರ್ಷಗಳು<br>(Years)</th><th class="c4">ಪ್ರಶ್ನೆ<br>(Qs)</th></tr>'
        for g in chunk:
            h += "<tr><td>%s</td><td class='c4'>%s</td><td class='c4'>%d</td></tr>" % (html.escape(g), yr(g) if not g.startswith("ಮಾದರಿ") else "—", cnt[g])
        h += "</table>"
    h += "</div><p class='note'>ಒಂದೇ ಪ್ರಶ್ನೆ ಹಲವು ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಬಂದಿದ್ದರೆ ಪ್ರತಿ ಪರೀಕ್ಷೆಗೂ ಎಣಿಸಲಾಗಿದೆ. (A question asked in several exams is counted once under each exam.)</p>"
    return h + "</body></html>"

def print_front(starts, F):
    open("front.html", "w", encoding="utf-8").write(front_html(starts, F))
    if os.path.exists("front.pdf"): os.remove("front.pdf")
    subprocess.run(["powershell", "-NoProfile", "-File", os.path.join(sp, "printretry.ps1"), "-html", os.path.join(sp, "front.html"), "-out", os.path.join(sp, "front.pdf"), "-tries", "2", "-maxwait", "150"], capture_output=True)
    if not os.path.exists("front.pdf"): raise SystemExit("FRONT PRINT FAILED")
    return len(pymupdf.open("front.pdf"))


import postc
def raw(key): return key + "_raw3.pdf"
lens = [len(pymupdf.open(raw(k))) + 1 for _, k, _ in CH]      # +1 = full-page photo after each chapter
F = 1
for attempt in range(3):
    starts = []; k = F + 1
    for L in lens: starts.append(k); k += L
    got = print_front(starts, F)
    if got == F: break
    F = got
print("front pages", F, "chapters start", starts)
doc = pymupdf.open("front.pdf"); toc = [[1, "\u0cb5\u0cbf\u0cb7\u0caf \u0cb8\u0cc2\u0c9a\u0cbf (Index)", 1]]
for i, p in enumerate(doc): postc.watermark(p); postc.header_footer(p, i + 1)
for (lab, key, fn), st in zip(CH, starts):
    toc.append([1, "\u0c85\u0ca7\u0ccd\u0caf\u0cbe\u0caf " + NAME[key] if not NAME[key].startswith("\u0c85\u0ca7\u0ccd\u0caf\u0cbe\u0caf") else NAME[key], st])
    d = pymupdf.open(raw(key)); first = len(doc)
    for i, p in enumerate(d):
        postc.watermark(p); postc.header_footer(p, first + i + 1)
    postc.add_end_page(d)
    doc.insert_pdf(d)
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity - chapter-wise PYQ, Kannada (colour edition)"})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages", len(toc), "bookmarks")
