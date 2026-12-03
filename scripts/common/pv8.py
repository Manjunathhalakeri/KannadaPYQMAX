import pymupdf
d=pymupdf.open("chH08_h_raw3.pdf"); print(len(d))
d[0].get_pixmap(dpi=90).save("h08_p1.png")
for i,p in enumerate(d):
    if "Answers" in p.get_text() and i>2: d[i+0].get_pixmap(dpi=90).save("h08_pa.png"); print("answers page",i+1); break
