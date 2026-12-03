import pymupdf
d=pymupdf.open(r"C:\Users\SCL\Downloads\Medieval History-1 (2).pdf")
d[15].get_pixmap(dpi=220,clip=pymupdf.Rect(375,50,560,170)).save(r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_imgMed\z16a.png")
