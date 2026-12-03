import glob, pymupdf, re
for f in sorted(glob.glob("ch*_k2_raw3.pdf")):
    d=pymupdf.open(f); sp=[]; mn=0
    for i,p in enumerate(d):
        w=p.get_text("words"); ys=[x[3] for x in w]
        t=p.get_text(); mn+=t.count("ನೆನಪಿನ ಸೂತ್ರ")
        fill=max(ys)/p.rect.height if ys else 0
        if fill<0.9 and i<len(d)-1: sp.append((i+1,round(fill,2)))
    print(f,len(d),"mnem labels",mn,"sparse non-last pages",sp)
