import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
p=int(sys.argv[2]); x0,y0,x1,y1=map(float,sys.argv[3:7]); dpi=int(sys.argv[7]) if len(sys.argv)>7 else 300
doc[p-1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0,y0,x1,y1)).save(sys.argv[1])
