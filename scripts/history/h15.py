import os, sys, pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae')]
p=os.path.join(d,f[0]); doc=pymupdf.open(p)
out=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_brk15'
# usage: h15.py page [rot] [n parts] [dpi]
pg=int(sys.argv[1]); rot=int(sys.argv[2]) if len(sys.argv)>2 else 0
n=int(sys.argv[3]) if len(sys.argv)>3 else 2
dpi=int(sys.argv[4]) if len(sys.argv)>4 else 180
page=doc[pg-1]
mat=pymupdf.Matrix(dpi/72,dpi/72).prerotate(rot)
pix=page.get_pixmap(matrix=mat)
from PIL import Image
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
W,H=im.size
for i in range(n):
    y0=max(0,int(H*i/n)-40); y1=min(H,int(H*(i+1)/n)+40)
    im.crop((0,y0,W,y1)).save(os.path.join(out,f'h{pg}_{i}.png'))
print(W,H)
