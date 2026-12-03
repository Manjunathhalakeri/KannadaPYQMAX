import pymupdf, os
d = pymupdf.open(r"E:\New folder (7)\ಬ್ರಹ್ಮಾಸ್ತ್ರ ಅರ್ಥಶಾಸ್ತ್ರ.pdf")
d[120].get_pixmap(dpi=120).save(r"E:\History_Kannada_Book\work\eco\br_hi.png")
