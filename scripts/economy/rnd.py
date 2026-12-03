import pymupdf
d = pymupdf.open(r"E:\New folder (7)\ಬ್ರಹ್ಮಾಸ್ತ್ರ ಅರ್ಥಶಾಸ್ತ್ರ.pdf")
print(len(d), d[0].rect)
for p in (4, 120, 300):
    d[p].get_pixmap(dpi=60).save(r"E:\History_Kannada_Book\work\eco\br_%d.png" % p)
