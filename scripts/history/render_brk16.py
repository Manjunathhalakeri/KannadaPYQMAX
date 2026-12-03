import os, sys, pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
if not f: f=[x for x in os.listdir(d) if x.endswith('.pdf') and 260e6<os.path.getsize(os.path.join(d,x))<275e6]
p=os.path.join(d,f[0]); doc=pymupdf.open(p); print(len(doc))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
a,b=int(sys.argv[2]),int(sys.argv[3])
for i in range(a,b+1):
    pg=doc[i-1]; pix=pg.get_pixmap(dpi=int(sys.argv[4]) if len(sys.argv)>4 else 130); pix.save(os.path.join(out,f'p{i}.png'))
    print(i,pg.rect)
