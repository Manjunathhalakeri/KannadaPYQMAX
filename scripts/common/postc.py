import sys, os, io, math
# usage: postc.py <in_raw.pdf> <out.pdf> [page_offset]
#   adds, in this order: author photos in the free space at column bottoms (sized to the space), diagonal watermark,
#   top-right header "MAHESH PYQ" (+ Telegram link), footer (MAHESH PYQ centre, page number right, Telegram link left)
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
mm = 72 / 25.4
TG = "https://t.me/Bmayoo"
GREEN = (0.024, 0.373, 0.275); GREEN2 = (0.016, 0.471, 0.341); YEL = (1.0, 0.839, 0.039); INDIGO = (0.231, 0.22, 0.576)
IMG = {"photo": r"E:\History_Kannada_Book\work\images\4.jpg",
       "banner": r"E:\History_Kannada_Book\work\images\4.jpg"}
# face centre (fraction of image) used when a small space needs a crop
FACE = {"photo": (0.50, 0.30), "banner": (0.45, 0.17)}
from PIL import Image
SZ = {k: Image.open(v).size for k, v in IMG.items()}
ASP = {k: SZ[k][0] / SZ[k][1] for k in SZ}

MIN_FREE = 22 * mm          # smallest free height that gets an image
GAP = 2.2 * mm

def col_geometry(page):
    w, h = page.rect.width, page.rect.height
    x0 = 11 * mm; usable = w - 11 * mm - 3 * mm; gap = 4 * mm; cw = (usable - 2 * gap) / 3
    cols = [(x0 + i * (cw + gap), x0 + i * (cw + gap) + cw) for i in range(3)]
    return cols, 7 * mm, h - 5 * mm

def content_bottoms(page, cols, top):
    h = page.rect.height; bot = [top] * 3
    items = []
    for b in page.get_text("blocks"):
        if b[4].strip(): items.append(pymupdf.Rect(b[:4]))
    for d in page.get_drawings():
        r = d["rect"]
        if r.height > 0.5 * h or r.width < 0.6: continue          # column rules
        items.append(pymupdf.Rect(r))
    for im in page.get_image_info():
        items.append(pymupdf.Rect(im["bbox"]))
    for r in items:
        if r.height < 0.2 and r.width < 0.2: continue
        for i, (a, b) in enumerate(cols):
            if r.x1 > a + 1 and r.x0 < b - 1: bot[i] = max(bot[i], r.y1)
    return bot

def fit_image(page, key, box, crop_face=False):
    """draw image `key` inside box (x0,y0,x1,y1); small boxes get a face crop that fills the box, big boxes the whole picture."""
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    W, H = SZ[key]
    if crop_face:
        r = bw / bh                      # target aspect
        cw = W * 0.92; ch = cw / r
        if ch > H * 0.55: ch = H * 0.55; cw = ch * r
        fx, fy = FACE[key]
        cx0 = min(max(fx * W - cw / 2, 0), W - cw); cy0 = min(max(fy * H - ch * 0.42, 0), H - ch)
        im = Image.open(IMG[key]).convert("RGB").crop((int(cx0), int(cy0), int(cx0 + cw), int(cy0 + ch)))
        bio = io.BytesIO(); im.save(bio, "JPEG", quality=92)
        page.insert_image(pymupdf.Rect(box), stream=bio.getvalue(), keep_proportion=False)
        page.draw_rect(pymupdf.Rect(box), color=GREEN2, width=0.8, radius=0.04)
        return
    a = ASP[key]
    if bw / bh > a: ih = bh; iw = ih * a
    else: iw = bw; ih = iw / a
    r = pymupdf.Rect(x0 + (bw - iw) / 2, y0 + (bh - ih) / 2, x0 + (bw - iw) / 2 + iw, y0 + (bh - ih) / 2 + ih)
    page.insert_image(r, filename=IMG[key], keep_proportion=True)
    page.draw_rect(r, color=GREEN2, width=0.8, radius=0.02)

def place_images(page, state):
    cols, top, lim = col_geometry(page)
    bot = content_bottoms(page, cols, top)
    free = [lim - b - GAP for b in bot]
    i = 0; n = 0
    while i < 3:
        if free[i] < MIN_FREE: i += 1; continue
        j = i
        while j + 1 < 3 and free[j + 1] >= MIN_FREE: j += 1
        y0 = max(bot[i:j + 1]) + GAP; hbox = lim - y0
        if hbox < MIN_FREE: i = j + 1; continue
        x0, x1 = cols[i][0], cols[j][1]; ncol = j - i + 1
        if hbox >= 70 * mm or ncol > 1:
            # large space: whole pictures (one per column width, side by side when there is room)
            keys = []
            k = state["k"]
            order = ["banner", "photo"] if k % 2 == 0 else ["photo", "banner"]
            wtot = 0; ihs = min(hbox, 120 * mm)
            row = []
            for key in order:
                iw = min(ihs * ASP[key], x1 - x0);
                if wtot + iw + (1.5 * mm if row else 0) <= (x1 - x0) + 0.1: row.append((key, iw)); wtot += iw + (1.5 * mm if len(row) > 1 else 0)
            if not row: row = [(order[0], min(ihs * ASP[order[0]], x1 - x0))]
            ncount = len(row); total = sum(w for _, w in row) + 1.5 * mm * (ncount - 1)
            xs = x0 + ((x1 - x0) - total) / 2
            for key, iw in row:
                fit_image(page, key, (xs, y0, xs + iw, y0 + ihs)); xs += iw + 1.5 * mm
            state["k"] += 1; n += 1
        else:
            key = "photo" if state["k"] % 2 == 0 else "banner"
            hh = min(hbox, 42 * mm)
            fit_image(page, key, (x0, y0, x1, y0 + hh), crop_face=True); state["k"] += 1; n += 1
        i = j + 1
    return n

def watermark(page):
    w, h = page.rect.width, page.rect.height
    t = "MAHESH HUGAR"; fs = 52
    tw = pymupdf.get_text_length(t, fontname="hebo", fontsize=fs)
    ang = 52
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    cx, cy = w / 2, h / 2
    p = pymupdf.Point(cx - tw / 2 * ca + fs * 0.18 * sa, cy + tw / 2 * sa + fs * 0.18 * ca)
    page.insert_text(p, t, fontsize=fs, fontname="hebo", color=(0.02, 0.37, 0.27), fill_opacity=0.13,
                     morph=(p, pymupdf.Matrix(ang)), overlay=False)

def header_footer(page, num):
    w, h = page.rect.width, page.rect.height
    # top-right: MAHESH PYQ badge + Telegram link text
    t = "MAHESH PYQ"; fs = 8
    tw = pymupdf.get_text_length(t, fontname="hebo", fontsize=fs)
    br = pymupdf.Rect(w - 3 * mm - tw - 4 * mm, 1.4 * mm, w - 3 * mm, 5.4 * mm)
    page.draw_rect(br, color=None, fill=GREEN, radius=0.3)
    page.insert_text((br.x0 + 2 * mm, br.y0 + 2.85 * mm), t, fontsize=fs, fontname="hebo", color=YEL)
    page.insert_link({"kind": pymupdf.LINK_URI, "from": br, "uri": TG})
    s = "t.me/Bmayoo"; sw = pymupdf.get_text_length(s, fontname="helv", fontsize=7)
    lr = pymupdf.Rect(br.x0 - 2 * mm - sw, 1.4 * mm, br.x0 - 2 * mm, 5.4 * mm)
    page.insert_text((lr.x0, lr.y0 + 2.85 * mm), s, fontsize=7, fontname="helv", color=INDIGO)
    page.insert_link({"kind": pymupdf.LINK_URI, "from": lr, "uri": TG})
    # footer: telegram left, MAHESH PYQ centre, page number right
    y = h - 1.9 * mm; fs = 7.0
    ft = "Telegram: t.me/Bmayoo"; fw = pymupdf.get_text_length(ft, fontname="helv", fontsize=6.5)
    page.insert_text((11 * mm, y), ft, fontsize=6.5, fontname="helv", color=INDIGO)
    page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(11 * mm, y - 6, 11 * mm + fw, y + 2), "uri": TG})
    t2 = "MAHESH PYQ"; tw2 = pymupdf.get_text_length(t2, fontname="hebo", fontsize=fs)
    cx = (11 * mm + w - 3 * mm) / 2
    page.insert_text((cx - tw2 / 2, y), t2, fontsize=fs, fontname="hebo", color=GREEN)
    s2 = str(num); sw2 = pymupdf.get_text_length(s2, fontname="hebo", fontsize=7.5)
    page.insert_text((w - 3 * mm - sw2, y), s2, fontsize=7.5, fontname="hebo", color=GREEN)

END_IMG = r"E:\History_Kannada_Book\work\images\4.jpg"
def add_end_page(doc):
    """one full-page picture after the chapter (cover-fit: the picture fills the page, only a sliver is trimmed)"""
    w, h = doc[0].rect.width, doc[0].rect.height
    im = Image.open(END_IMG).convert("RGB"); W, H = im.size
    tr = w / h
    if W / H > tr: nw = int(H * tr); x0 = (W - nw) // 2; im = im.crop((x0, 0, x0 + nw, H))
    else: nh = int(W / tr); y0 = (H - nh) // 2; im = im.crop((0, y0, W, y0 + nh))
    bio = io.BytesIO(); im.save(bio, "JPEG", quality=95)
    pg = doc.new_page(width=w, height=h)
    pg.insert_image(pg.rect, stream=bio.getvalue(), keep_proportion=False)

def process(doc, first_num=1, state=None, skip_images=()):
    state = state or {"k": 0}; placed = 0
    for i, p in enumerate(doc):
        if os.environ.get("IMAGES") == "1" and i not in skip_images: placed += place_images(p, state)
        watermark(p); header_footer(p, first_num + i)
    return placed

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    off = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    d = pymupdf.open(src)
    n = process(d, off)
    add_end_page(d)
    d.save(out, garbage=3, deflate=True); print("saved", out, len(d), "pages;", n, "image blocks")




