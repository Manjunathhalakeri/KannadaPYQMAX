import io
s = io.open("finish_h.py", encoding="utf-8-sig").read()
s = s.replace('open("front.css"', 'open("front_c.css"').replace('os.environ.get("KEYSUF", "h")', 'os.environ.get("KEYSUF", "hc")')
i = s.index("lens = [len(pymupdf.open(raw(k)))")
tail = '''import postc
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
doc = pymupdf.open("front.pdf"); toc = [[1, "\\u0cb5\\u0cbf\\u0cb7\\u0caf \\u0cb8\\u0cc2\\u0c9a\\u0cbf (Index)", 1]]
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
'''
io.open("finish_hc.py", "w", encoding="utf-8").write(s[:i] + tail)
