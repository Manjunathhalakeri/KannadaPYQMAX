import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
p=int(sys.argv[1]); x0,y0,x1,y1=[float(v) for v in sys.argv[2:6]]
pg=d[p-1]; s=pg.rect.width/1075.0
clip=pymupdf.Rect(x0*s,y0*s,x1*s,y1*s)
pg.get_pixmap(dpi=int(sys.argv[6]) if len(sys.argv)>6 else 220,clip=clip).save(sys.argv[7] if len(sys.argv)>7 else r"%s\zz.png"%r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\png04")
