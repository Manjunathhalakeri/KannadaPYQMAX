import os, sys, pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
out=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_brk15'
# usage: c15.py page x0 y0 x1 y1 (fractions) dpi name
pg=int(sys.argv[1]); x0,y0,x1,y1=map(float,sys.argv[2:6]); dpi=int(sys.argv[6]); name=sys.argv[7]
page=doc[pg-1]; r=page.rect
clip=pymupdf.Rect(r.x0+r.width*x0, r.y0+r.height*y0, r.x0+r.width*x1, r.y0+r.height*y1)
page.get_pixmap(dpi=dpi, clip=clip).save(os.path.join(out,name+'.png'))
