import sys, os, re, glob, collections, pymupdf
# usage: merge_book.py <m|k> <out.pdf> <deliverables dir>
# Merges the per-chapter RAW pdfs (no numbers, no watermark) of one language, stamps continuous "n / N"
# numbers, adds the 'Mahesh PYQ' watermark and chapter bookmarks.
lang, out, deliv = sys.argv[1], sys.argv[2], sys.argv[3]
folder = "New_Format_English" if lang == "m" else "New_Format_Kannada"
suffix = "English" if lang == "m" else "Kannada"
mm = 72 / 25.4
chap = []  # (raw file, delivered file, suffix for toc)
for n in range(1, 27):
    if n == 17:
        # part 1: pick the raw whose page count equals the delivered part 1
        dl = os.path.join(deliv, folder, f"Polity_Chapter_17_Part1_{suffix}.pdf")
        cnt = len(pymupdf.open(dl))
        cands = [f for f in glob.glob("ch17a*_raw.pdf") if len(pymupdf.open(f)) == cnt]
        want = (["ch17a_m2_raw.pdf", "ch17a_m_raw.pdf"] if lang == "m" else ["ch17a_mk_raw.pdf", "ch17a_kb_raw.pdf", "ch17a_kn_raw.pdf"])
        cands = [c for c in want if c in cands] or cands
        if not cands: raise SystemExit("no raw for chapter 17 part 1 with %d pages" % cnt)
        chap.append((cands[0], dl, " (Part 1)"))
        chap.append((f"ch17b_{lang}_raw.pdf", os.path.join(deliv, folder, f"Polity_Chapter_17_Part2_{suffix}.pdf"), " (Part 2)"))
    else:
        chap.append((f"ch{n:02d}_{lang}_raw.pdf", os.path.join(deliv, folder, f"Polity_Chapter_{n:02d}_{suffix}.pdf"), ""))
info = []; total = 0; ok = True
for raw, dl, suf in chap:
    if not os.path.exists(raw) or not os.path.exists(dl):
        print("MISSING", raw, dl); ok = False; continue
    r = pymupdf.open(raw); f = pymupdf.open(dl)
    if len(r) != len(f):
        print("PAGE COUNT DIFF", raw, len(r), dl, len(f)); ok = False; continue
    bad = 0
    for i in range(len(f)):
        a = collections.Counter(w[4] for w in f[i].get_text("words")); b = collections.Counter(w[4] for w in r[i].get_text("words"))
        a[str(i + 1)] -= 1; a["Mahesh"] -= 1; a["PYQ"] -= 1; a = +a
        if a != b: bad += 1
    if bad: print("TEXT DIFF", raw, "pages differing:", bad); ok = False
    first = r[0].get_text().strip().split("\n")[0].strip()
    title = first if first else os.path.basename(dl)
    if suf: title = title.split(" (")[0] + suf
    info.append((raw, title, len(r))); total += len(r)
print("all raws match delivered chapters:", ok, "total pages", total)
if not ok: raise SystemExit(1)
doc = pymupdf.open(); toc = []; k = 0
for raw, title, n in info:
    r = pymupdf.open(raw)
    toc.append([1, title, k + 1])
    for page in r:
        k += 1
        w, h = page.rect.width, page.rect.height
        txt = f"{k} / {total}"; fs = 6.5
        tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=fs)
        page.insert_text((w / 2 - tw / 2, h - 1.4 * mm), txt, fontsize=fs, fontname="helv", color=(0, 0, 0))
    doc.insert_pdf(r)
# watermark
text = "Mahesh PYQ"; fs = 78
font = pymupdf.Font("helv"); tw = font.text_length(text, fontsize=fs)
for page in doc:
    w, h = page.rect.width, page.rect.height
    c = pymupdf.Point(w / 2, h / 2)
    p = pymupdf.Point(c.x - tw / 2, c.y + fs * 0.35)
    page.insert_text(p, text, fontsize=fs, fontname="helv", color=(0.55, 0.55, 0.55),
                     fill_opacity=0.16, stroke_opacity=0.16, morph=(c, pymupdf.Matrix(45)), overlay=False)
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity: Chapter-wise PYQ Compilation (%s)" % ("English" if lang == "m" else "Kannada")})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages")
for t in toc: print(t[2], t[1])
