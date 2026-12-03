import sys, pymupdf
src, dst = sys.argv[1], sys.argv[2]
d = pymupdf.open(src)
mm = 72 / 25.4
for i, page in enumerate(d):
    w, h = page.rect.width, page.rect.height
    txt = str(i + 1)
    fs = 6.5
    tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=fs)
    # baseline 1.4 mm above the bottom edge, centred: sits inside the 3 mm bottom margin
    page.insert_text((w / 2 - tw / 2, h - 1.4 * mm), txt, fontsize=fs, fontname="helv", color=(0, 0, 0))
d.save(dst, garbage=3, deflate=True)
print("stamped", d.page_count)
