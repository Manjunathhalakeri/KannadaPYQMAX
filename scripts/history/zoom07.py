import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')][0]
doc=pymupdf.open(os.path.join(d,f))
p,x0,y0,x1,y1=map(float,sys.argv[1:6]); dpi=int(sys.argv[6]) if len(sys.argv)>6 else 300
pg=doc[int(p)-1]
pg.get_pixmap(dpi=dpi,clip=pymupdf.Rect(x0,y0,x1,y1)).save(sys.argv[7] if len(sys.argv)>7 else r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\z07.png')
