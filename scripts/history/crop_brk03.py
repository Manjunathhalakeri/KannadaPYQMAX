import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and os.path.getsize(os.path.join(d,x))>250000000][0]
doc=pymupdf.open(os.path.join(d,f))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
dpi=int(sys.argv[4])
boxes={'L1':(0,40,335,430),'L2':(0,410,335,830),'R1':(250,40,595,430),'R2':(250,410,595,830)}
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]
    for k,b in boxes.items():
        pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(*b)).save(os.path.join(out,f'p{p:03d}{k}.png'))
