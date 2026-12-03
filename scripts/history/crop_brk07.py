import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')][0]
doc=pymupdf.open(os.path.join(d,f))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
dpi=int(sys.argv[4])
boxes={'L1':(0,30,300,460),'L2':(0,420,300,842),'R1':(280,30,595,460),'R2':(280,420,595,842),'K':(0,740,595,842)}
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]
    for k,b in boxes.items():
        pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(*b)).save(os.path.join(out,f'p{p:03d}{k}.png'))
