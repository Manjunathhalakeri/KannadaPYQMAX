import pymupdf
d=pymupdf.open(r"C:\Users\SCL\Downloads\Medieval History-1 (2).pdf")
def z(p,box,name):
    d[p-1].get_pixmap(dpi=200,clip=pymupdf.Rect(*box)).save(r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_imgMed\%s.png"%name)
# scale: png 1080 px wide ~ 595pt => 0.551 pt/px
z(10,(35,285,350,550),"z10a")
z(10,(215,30,375,290),"z10b")
