import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; i = int(sys.argv[2]); x0,y0,x1,y1 = map(float, sys.argv[3:7]); dpi = int(sys.argv[7]); nm = sys.argv[8]
pg = doc[i-1]; W, H = pg.rect.width, pg.rect.height
pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0*W, y0*H, x1*W, y1*H)).save(os.path.join(out, nm + '.png'))
