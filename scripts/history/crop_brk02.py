import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
dpi=int(sys.argv[4]) if len(sys.argv)>4 else 180
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]; r=pg.rect; W,H=r.width,r.height
    pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(0,H*0.05,W*0.56,H*0.97)).save(os.path.join(out,f'p{p:03d}L.png'))
    pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(W*0.44,H*0.05,W,H*0.97)).save(os.path.join(out,f'p{p:03d}R.png'))
