import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\SSC_history Chapterwise .pdf")
for i,p in enumerate(d):
    t=p.get_text("text")
    if "Q.260." in t:
        print(i)
        k=t.find("Q.260.")
        print(ascii(t[k-200:k+900]))
        pix=p.get_pixmap(dpi=100); pix.save("pg.png")
