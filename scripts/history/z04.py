import os,sys,pymupdf
# usage: z04.py page x0 y0 x1 y1 (fractions) out
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
p=int(sys.argv[1]); a=[float(v) for v in sys.argv[2:6]]
pg=doc[p-1]; r=pg.rect
pg.get_pixmap(dpi=260,clip=pymupdf.Rect(a[0]*r.width,a[1]*r.height,a[2]*r.width,a[3]*r.height)).save(sys.argv[6])
