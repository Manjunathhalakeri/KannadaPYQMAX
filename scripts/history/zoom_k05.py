import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; i = int(sys.argv[2]); x0,y0,x1,y1 = map(float, sys.argv[3:7]); tag = sys.argv[7]
doc[i-1].get_pixmap(dpi=280, clip=pymupdf.Rect(x0,y0,x1,y1)).save(os.path.join(out, f'z{i:03d}{tag}.png'))
