import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0')]
doc=pymupdf.open(os.path.join(d,f[0]))
p=int(sys.argv[2]); x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]]
pg=doc[p-1]; r=pg.rect
pg.get_pixmap(dpi=int(sys.argv[7]) if len(sys.argv)>7 else 250,clip=pymupdf.Rect(x0*r.width,y0*r.height,x1*r.width,y1*r.height)).save(sys.argv[1])
