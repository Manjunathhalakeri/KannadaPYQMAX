import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
if sys.argv[1]=='rects':
    for i in range(int(sys.argv[2]), int(sys.argv[3])+1): print(i, doc[i-1].rect.width, doc[i-1].rect.height)
    sys.exit()
out=sys.argv[1]; p=int(sys.argv[2]); n=int(sys.argv[3]); dpi=int(sys.argv[4]); ov=10
r=doc[p-1].rect; w=r.width/n
for k in range(n):
    doc[p-1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(max(0,k*w-ov),0,min(r.width,(k+1)*w+ov),r.height)).save(os.path.join(out,f's{p}_{k}.png'))
