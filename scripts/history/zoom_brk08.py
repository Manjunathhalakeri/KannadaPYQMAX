import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')][0]
doc=pymupdf.open(os.path.join(d,f))
out=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img08z'
os.makedirs(out,exist_ok=True)
p=int(sys.argv[1]); side=sys.argv[2]; y0=float(sys.argv[3]); y1=float(sys.argv[4])
r=doc[p-1].rect
x0,x1=(0,r.width*0.53) if side=='L' else (r.width*0.46,r.width)
doc[p-1].get_pixmap(dpi=200,clip=pymupdf.Rect(x0,r.height*y0,x1,r.height*y1)).save(os.path.join(out,f'p{p}{side}_{int(y0*100)}.png'))
print(r)
