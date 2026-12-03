import sys, os, re, collections, pymupdf
deliv, out = sys.argv[1], sys.argv[2]
mm = 72 / 25.4
chap = []
for n in range(1, 27):
    if n == 17:
        chap.append(("Polity_Chapter_17_Part1_Print.pdf", "ch17a_raw.pdf", " (Part 1)"))
        chap.append(("Polity_Chapter_17_Part2_Print.pdf", "ch17b_raw.pdf", " (Part 2)"))
    else:
        raw = f"ch{n:02d}_raw.pdf" if n <= 3 else f"ch{n}_raw.pdf"
        chap.append((f"Polity_Chapter_{n:02d}_Print.pdf", raw, ""))
# 1) raw must equal the delivered chapter (same pages, same words apart from the old page number)
ok = True; total = 0; info = []
for fin, raw, suf in chap:
    f = pymupdf.open(os.path.join(deliv, fin)); r = pymupdf.open(raw)
    bad = 0
    if len(f) != len(r):
        print("PAGE COUNT DIFF", fin, len(f), raw, len(r)); ok = False
    else:
        for i in range(len(f)):
            a = collections.Counter(w[4] for w in f[i].get_text("words")); b = collections.Counter(w[4] for w in r[i].get_text("words"))
            a[str(i + 1)] -= 1
            a = +a
            if a != b: bad += 1
        if bad: print("TEXT DIFF", fin, "pages differing:", bad); ok = False
    first = f[0].get_text().strip().split("\n")[0].strip()
    title = first if first.lower().startswith("chapter") else fin
    if suf: title = title.split(" (")[0] + suf
    info.append((raw, title, len(r))); total += len(r)
print("raw matches delivered:", ok, "total pages", total)
if not ok: raise SystemExit(1)
# 2) stamp continuous numbers on the raw pages and merge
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
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity: Chapter-wise PYQ Compilation (Chapters 1-26)"})
doc.save(out, garbage=3, deflate=True)
print("saved", out, len(doc), "pages")
for t in toc: print(t[2], t[1])
