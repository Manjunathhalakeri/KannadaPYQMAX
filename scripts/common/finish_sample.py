import sys, os
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf, postc
raw, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
d = pymupdf.open(raw)
for i, p in enumerate(d):
    postc.watermark(p); postc.header_footer(p, i + 1)
postc.add_end_page(d)
d.set_toc([[1, title, 1]])
d.set_metadata({"title": title})
d.save(out, garbage=3, deflate=True)
print("saved", out, len(d), "pages")
