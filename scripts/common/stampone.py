import sys, pymupdf
mm = 72 / 25.4
src, out = sys.argv[1], sys.argv[2]
d = pymupdf.open(src)
for i, p in enumerate(d):
    w, h = p.rect.width, p.rect.height; fs = 7.0; y = h - 1.9 * mm
    t = "MAHESH PYQ"; tw = pymupdf.get_text_length(t, fontname="hebo", fontsize=fs)
    cx = (11 * mm + w - 3 * mm) / 2
    p.insert_text((cx - tw / 2, y), t, fontsize=fs, fontname="hebo", color=(0, 0, 0))
    s = str(i + 1); sw = pymupdf.get_text_length(s, fontname="hebo", fontsize=7.5)
    p.insert_text((w - 3 * mm - sw, y), s, fontsize=7.5, fontname="hebo", color=(0, 0, 0))
d.save(out, garbage=3, deflate=True); print(len(d))
