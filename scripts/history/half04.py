import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
doc=pymupdf.open(os.path.join(d,f[0]))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]; r=pg.rect
    for i,(y0,y1) in enumerate([(0,r.height*0.52),(r.height*0.48,r.height)]):
        pg.get_pixmap(dpi=175,clip=pymupdf.Rect(0,y0,r.width,y1)).save(os.path.join(out,f'p{p:03d}_{i}.png'))
