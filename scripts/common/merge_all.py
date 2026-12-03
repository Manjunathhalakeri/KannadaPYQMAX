import sys, glob, os, re
import pymupdf

src_dir, out = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(src_dir, "Polity_Chapter_*_Print.pdf")))
doc = pymupdf.open()
toc = []
for f in files:
    d = pymupdf.open(f)
    start = len(doc)
    first = d[0].get_text().strip().split("\n")[0].strip()
    m = re.search(r"_(\d+)(?:_(Part\d))?_Print", os.path.basename(f))
    title = first if first.lower().startswith("chapter") else os.path.basename(f)
    if m and m.group(2):
        title = "Chapter " + str(int(m.group(1))) + ": " + re.sub(r"^Chapter \d+:\s*", "", title).split(" (")[0] + " (" + m.group(2).replace("Part", "Part ") + ")"
    doc.insert_pdf(d)
    toc.append([1, title, start + 1])
    print(os.path.basename(f), len(d), "pages ->", title, flush=True)
    d.close()
doc.set_toc(toc)
doc.set_metadata({"title": "Indian Polity: Chapter-wise PYQ Compilation (Chapters 1-26)"})
doc.save(out, garbage=3, deflate=True)
print("TOTAL pages", len(doc))
sizes = {(round(p.rect.width * 25.4 / 72, 1), round(p.rect.height * 25.4 / 72, 1)) for p in doc}
print("page sizes mm", sizes)
