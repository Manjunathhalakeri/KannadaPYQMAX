import sys, os, pymupdf
# usage: merge_book2.py <out.pdf>
# Merges the new-layout Kannada RAW chapter pdfs (chNN_k2_raw.pdf), stamps continuous "n / N" numbers
# (centred on the text area, which has a binding gutter on the right), adds the watermark and bookmarks.
out = sys.argv[1]
mm = 72 / 25.4
files = []
for n in range(1, 27):
    if n == 17:
        files.append(("ch17a_k2_raw.pdf", " (Part 1)")); files.append(("ch17b_k2_raw.pdf", " (Part 2)"))
    else:
        files.append(("ch%02d_k2_raw.pdf" % n, ""))
info = []; total = 0
for f, suf in files:
    if not os.path.exists(f): raise SystemExit("MISSING " + f)
    r = pymupdf.open(f)
    title = r[0].get_text().strip().split("\n")[0].strip()
    if suf: title = title.split(" (")[0] + suf
    info.append((f, title, len(r))); total += len(r)
print("total pages", total)
doc = pymupdf.open(); toc = []; k = 0
for f, title, n in info:
    r = pymupdf.open(f)
    toc.append([1, title, k + 1])
    for page in r:
        k += 1
        w, h = page.rect.width, page.rect.height
        txt = "%d / %d" % (k, total); fs = 6.5
        tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=fs)
        page.insert_text(((3 * mm + w - 11 * mm) / 2 - tw / 2, h - 1.4 * mm), txt, fontsize=fs, fontname="helv", color=(0, 0, 0))
    doc.insert_pdf(r)
text = "Mahesh PYQ"; fs = 78
font = pymupdf.Font("helv"); tw = font.text_length(text, fontsize=fs)
for page in doc:
    w, h = page.rect.width, page.rect.height
    c = pymupdf.Point(w / 2, h / 2)
    p = pymupdf.Point(c.x - tw / 2, c.y + fs * 0.35)
    page.insert_text(p, text, fontsize=fs, fontname="helv", color=(0.55, 0.55, 0.55),
                     fill_opacity=0.16, stroke_opacity=0.16, morph=(c, pymupdf.Matrix(45)), overlay=False)
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity: Chapter-wise PYQ Compilation (Kannada)"})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages,", len(toc), "bookmarks")
for (f, title, n), t in zip(info, toc): print(t[2], n, f)
