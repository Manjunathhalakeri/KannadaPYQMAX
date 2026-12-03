import os, sys, pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
pg=int(sys.argv[1]); x0,y0,x1,y1=[float(v) for v in sys.argv[2:6]]; out=sys.argv[6]
r=doc[pg-1].rect
clip=pymupdf.Rect(x0*r.width,y0*r.height,x1*r.width,y1*r.height)
doc[pg-1].get_pixmap(dpi=int(sys.argv[7]),clip=clip).save(out)
