import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
p = int(sys.argv[1]); x0, y0, x1, y1 = [float(v) for v in sys.argv[2:6]]
dpi = int(sys.argv[6]) if len(sys.argv) > 6 else 300
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img_brk06', 'zz.png')
doc[p-1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0, y0, x1, y1)).save(out)
