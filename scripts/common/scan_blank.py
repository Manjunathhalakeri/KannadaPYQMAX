import glob, pymupdf
for f in sorted(glob.glob("ch*_k2_raw.pdf")):
    d = pymupdf.open(f); out=[]
    for i,p in enumerate(d):
        w = p.get_text("words")
        # fill: max y of words relative
        ys=[x[3] for x in w if x[3] < p.rect.height-10]
        fill = (max(ys)/p.rect.height) if ys else 0
        if len(w) < 120 or fill < 0.5: out.append((i+1, len(w), round(fill,2)))
    print(f, len(d), out)
