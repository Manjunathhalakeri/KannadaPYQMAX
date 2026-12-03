import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and 250e6 < os.path.getsize(os.path.join(d,f)) < 290e6]
fs = [f for f in fs if f.startswith('\u0cac\u0ccd\u0cb0')] or fs
doc = pymupdf.open(os.path.join(d, fs[0]))
p = int(sys.argv[1]); x0,y0,x1,y1 = [float(v) for v in sys.argv[2:6]]; out = sys.argv[6]
doc[p-1].get_pixmap(dpi=230, clip=pymupdf.Rect(x0,y0,x1,y1)).save(out)
