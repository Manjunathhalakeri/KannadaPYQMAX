import sys, pymupdf
src, dst, text = sys.argv[1], sys.argv[2], sys.argv[3]
d = pymupdf.open(src)
fs = 78
font = pymupdf.Font("helv")
tw = font.text_length(text, fontsize=fs)
for page in d:
    w, h = page.rect.width, page.rect.height
    c = pymupdf.Point(w / 2, h / 2)
    # baseline start so that the text is centred on the page centre before rotation
    p = pymupdf.Point(c.x - tw / 2, c.y + fs * 0.35)
    page.insert_text(p, text, fontsize=fs, fontname="helv", color=(0.55, 0.55, 0.55),
                     fill_opacity=0.16, stroke_opacity=0.16, morph=(c, pymupdf.Matrix(45)), overlay=False)
d.save(dst, garbage=3, deflate=True)
print("watermarked", d.page_count)
