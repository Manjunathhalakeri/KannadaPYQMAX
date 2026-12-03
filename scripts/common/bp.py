import pymupdf
d=pymupdf.open("ch25_k2_raw3.pdf"); print(len(d))
d[17].get_pixmap(dpi=100).save("bul_prev.png")
