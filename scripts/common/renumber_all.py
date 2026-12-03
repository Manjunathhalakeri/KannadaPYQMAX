import sys, re, pymupdf
src, dst = sys.argv[1], sys.argv[2]
d = pymupdf.open(src)
mm = 72 / 25.4
n = d.page_count
removed = 0
for i, page in enumerate(d):
    w, h = page.rect.width, page.rect.height
    # find the old per-chapter number: a digits-only word centred at the bottom, baseline about 1.4 mm above the edge
    for x0, y0, x1, y1, t, *_ in page.get_text("words"):
        if re.fullmatch(r"\d{1,3}", t) and y0 > h - 5.5 * mm and abs((x0 + x1) / 2 - w / 2) < 6 * mm and (y1 - y0) < 9:
            page.add_redact_annot(pymupdf.Rect(x0 - 0.3, y0 - 0.3, x1 + 0.3, y1 + 0.3), fill=(1, 1, 1))
            removed += 1
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    txt = f"{i + 1} / {n}"
    fs = 6.5
    tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=fs)
    page.insert_text((w / 2 - tw / 2, h - 1.4 * mm), txt, fontsize=fs, fontname="helv", color=(0, 0, 0))
d.save(dst, garbage=3, deflate=True)
print("renumbered", n, "old numbers removed", removed)
