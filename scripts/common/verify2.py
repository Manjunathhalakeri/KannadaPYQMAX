import pymupdf, os, glob, re, sys
pdf, htmlf, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(outdir, exist_ok=True)
for f in glob.glob(os.path.join(outdir, "*.png")): os.remove(f)
d = pymupdf.open(pdf); r = d[0].rect
print("pages", d.page_count, "mm", round(r.width*25.4/72, 1), round(r.height*25.4/72, 1))
full = "".join(d[i].get_text() for i in range(d.page_count))
for w in ["PW", "OnlyIAS", "Arihant", "Pinnacle", "Brahmastra", "YCT", "ForumIAS"]: print(w, full.count(w))
print("answers start", [i+1 for i in range(d.page_count) if "ANSWERS AND EXPLANATIONS" in d[i].get_text()])
h = open(htmlf, encoding="utf-8").read()
print("year-before-question", len(re.findall(r"<b>\d+\. \[", h)))
print("questions", len(re.findall(r'class="qb"', h)), "answers", len(re.findall(r"ANSWER: \(", h)))
for i in range(d.page_count): d[i].get_pixmap(dpi=100).save(os.path.join(outdir, "p_%02d.png" % (i+1)))
