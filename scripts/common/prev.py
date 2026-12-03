import pymupdf
d=pymupdf.open("ch25_k2_raw3.pdf")
for i,p in enumerate(d):
    w=p.get_text("words")
    if any("ಉತ್ತರಗಳು" in x[4] for x in w) and i>0: print("answers start page", i+1); a=i
    ys=[x[3] for x in w]
    if i>=len(d)-2 or i==8: print(i+1, len(w), round(max(ys)/p.rect.height,2))
for k in (0,a):
    d[k].get_pixmap(dpi=90).save("prev_%d.png"%(k+1))
