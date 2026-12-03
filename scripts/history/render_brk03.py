import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
f=[x for x in f if os.path.getsize(os.path.join(d,x))>250000000];print(len(f),len(pymupdf.open(os.path.join(d,f[0]))))
doc=pymupdf.open(os.path.join(d,f[0]))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]
    pg.get_pixmap(dpi=int(sys.argv[4])).save(os.path.join(out,f'p{p:03d}.png'))
print(doc[60].rect)
