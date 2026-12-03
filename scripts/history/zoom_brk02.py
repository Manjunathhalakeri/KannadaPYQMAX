import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
p=int(sys.argv[1]); x0,y0,x1,y1=map(float,sys.argv[2:6])  # fractions
pg=doc[p-1]; W,H=pg.rect.width,pg.rect.height
pg.get_pixmap(dpi=int(sys.argv[6]) if len(sys.argv)>6 else 300,clip=pymupdf.Rect(W*x0,H*y0,W*x1,H*y1)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'brk02c','zoom.png'))
