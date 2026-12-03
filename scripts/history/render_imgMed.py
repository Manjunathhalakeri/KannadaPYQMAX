import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Medieval History-1 (2).pdf")
print(len(d), d[0].rect)
for i in range(0,16):
    d[i].get_pixmap(dpi=130).save(r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_imgMed\p%02d.png"%(i+1))
