import sys, os, re, json, glob, html, subprocess, collections
# usage: finish_h.py book <out.pdf>   front matter (index + exams table) + all 36 History chapters, continuous page numbers
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
mode, out = sys.argv[1], sys.argv[2]
mm = 72 / 25.4
KS = os.environ.get("KEYSUF", "hc")
CH = [(str(n), "chH%02d_%s" % (n, KS), "History_Chapter_%02d.pdf" % n) for n in range(1, 37)]

def stamp(page, num):
    w, h = page.rect.width, page.rect.height
    fs = 7.0; y = h - 1.9 * mm
    t = "MAHESH PYQ"; tw = pymupdf.get_text_length(t, fontname="hebo", fontsize=fs)
    cx = (11 * mm + w - 3 * mm) / 2
    page.insert_text((cx - tw / 2, y), t, fontsize=fs, fontname="hebo", color=(0, 0, 0))
    s = str(num); sw = pymupdf.get_text_length(s, fontname="hebo", fontsize=7.5)
    page.insert_text((w - 3 * mm - sw, y), s, fontsize=7.5, fontname="hebo", color=(0, 0, 0))

def raw(key): return key + "_raw3.pdf"

# ---------------- exam grouping (matched on tag with dots/spaces/dashes removed, upper case) ----------------
MODEL = "ಮಾದರಿ ಪ್ರಶ್ನೆಗಳು (Model questions)"
RULES = [
    (r"^\(?(UPSC|IAS|CSE|CIVILSERVICES|MINORITYUPSC|SCRA)|UPSCSCRA", "UPSC CSE / IAS (ನಾಗರಿಕ ಸೇವಾ ಪರೀಕ್ಷೆ)"),
    (r"^CDS", "CDS"), (r"^NDA", "NDA"), (r"^CAPF", "CAPF"),
    (r"^SSC", "SSC (CGL, CHSL, Stenographer ಇತ್ಯಾದಿ)"),
    (r"^RRB", "RRB (ರೈಲ್ವೆ ನೇಮಕಾತಿ, NTPC ಇತ್ಯಾದಿ)"),
    (r"^(KPSC|KAS|KES|FDA|SDA|PDO|RFO|KSET|KARTET|DED|CGS|GTTC|KEA|KMF)", "KPSC / KEA / ಕರ್ನಾಟಕದ ಇತರ ಪರೀಕ್ಷೆಗಳು (KAS, FDA, SDA, RFO, PDO, K-SET, TET ಇತ್ಯಾದಿ)"),
    (r"^(PSI|PC|CPC|RSI|CAR|DAR|KSP|KSISF)", "KSP (PSI, PC, CPC, CAR/DAR, RSI ಇತ್ಯಾದಿ)"),
    (r"^(UPPCS|UPPSC|UP|UDA|LDA|ARO|RO|UPRO|UPSSSC)", "UPPCS / UPPSC / UP ಕೆಳ ಅಧೀನ ಸೇವೆಗಳು (ಉತ್ತರ ಪ್ರದೇಶ)"),
    (r"BPSC", "BPSC (ಬಿಹಾರ)"),
    (r"^(MPPSC|MPPCS)", "MPPSC (ಮಧ್ಯ ಪ್ರದೇಶ)"),
    (r"^(RAS|RTS|RPSC)", "RAS / RTS (ರಾಜಸ್ಥಾನ)"),
    (r"^(UTTARAKHAND|UKPSC|UKPCS|UK)", "Uttarakhand PSC"),
    (r"^(JPSC|JHARKHAND)", "JPSC (ಜಾರ್ಖಂಡ್)"),
    (r"^(CGPSC|CHHATTISGARH)", "CGPSC (ಛತ್ತೀಸ್‌ಗಢ)"),
    (r"^HARYANA", "Haryana PSC"), (r"^WBCS", "WBCS (ಪಶ್ಚಿಮ ಬಂಗಾಳ)"),
    (r"^(EPFO|APFC)", "EPFO / APFC"),
]
OTHER = "ಇತರ ರಾಜ್ಯ PSC ಮತ್ತು ಇತರ ಪರೀಕ್ಷೆಗಳು (Other state PSCs and exams)"
def group(t):
    if "ಮಾದರಿ" in t: return MODEL
    if re.search(r"[ಀ-೿]", t): return RULES[6][1]
    t2 = re.sub(r"[.\s\-–—_,]+", "", t).upper()
    for rx, g in RULES:
        if re.search(rx, t2): return g
    return OTHER

meta = {}
for lab, key, fn in CH: meta[key] = json.load(open(key + "_meta.json", encoding="utf-8"))
NAME = {}
for lab, key, fn in CH:
    NAME[key] = re.sub(r"\s+", " ", meta[key]["title"]).strip()
cnt = collections.Counter(); yrs = collections.defaultdict(set)
for key in meta:
    for t in meta[key]["tags"]:
        g = group(t); cnt[g] += 1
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
    h += '<h1>ಭಾರತದ ಇತಿಹಾಸ (History)</h1><p class="sub">ಅಧ್ಯಾಯವಾರು ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳು, ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Chapter-wise Previous Year Questions with Answers and Explanations)</p>'
    h += '<h2>ವಿಷಯ ಸೂಚಿ (Index)</h2><table class="ix"><tr><th class="c1">ಅಧ್ಯಾಯ<br>(Ch.)</th><th>ಅಧ್ಯಾಯದ ಹೆಸರು (Chapter name)</th><th class="c3">ಪ್ರಶ್ನೆಗಳು<br>(Qs)</th><th class="c3">ಪುಟ<br>(Page)</th></tr>'
    for (lab, key, fn), st in zip(CH, starts):
        t = re.sub(r"^ಅಧ್ಯಾಯ\s*\d+\s*[:：]\s*", "", NAME[key])
        h += "<tr><td class='c1'>%s</td><td>%s</td><td class='c3'>%d</td><td class='c3'>%d</td></tr>" % (html.escape(lab), html.escape(t), meta[key]["n"], st)
    h += "<tr class='tot'><td></td><td>ಒಟ್ಟು ಪ್ರಶ್ನೆಗಳು (Total questions)</td><td class='c3'>%d</td><td></td></tr></table>" % total_q
    h += '<h2>ಈ ಪುಸ್ತಕದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ಪರೀಕ್ಷೆಗಳ ಹಿಂದಿನ ವರ್ಷದ ಪ್ರಶ್ನೆಗಳು (Exams whose PYQs are covered in this book)</h2>'
    half = (len(order) + 1) // 2
    h += '<div class="two">'
    for chunk in (order[:half], order[half:]):
        h += '<table class="ex"><tr><th>ಪರೀಕ್ಷೆ (Exam)</th><th class="c4">ವರ್ಷಗಳು<br>(Years)</th><th class="c4">ಪ್ರಶ್ನೆ<br>(Qs)</th></tr>'
        for g in chunk:
            h += "<tr><td>%s</td><td class='c4'>%s</td><td class='c4'>%d</td></tr>" % (html.escape(g), yr(g) if g != MODEL else "—", cnt[g])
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
lens = [len(pymupdf.open(raw(k))) + 1 for _, k, _ in CH]      # +1 = full-page photo after each chapter
only = os.environ.get("ONLY")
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
    toc.append([1, NAME[key], st])
    d = pymupdf.open(raw(key)); first = len(doc)
    for i, p in enumerate(d):
        postc.watermark(p); postc.header_footer(p, first + i + 1)
    postc.add_end_page(d)
    doc.insert_pdf(d)
doc.set_toc(toc)
doc.set_metadata({"title": "History - chapter-wise PYQ, Kannada (colour edition)"})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages", len(toc), "bookmarks")
