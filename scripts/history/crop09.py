import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3]); dpi = int(sys.argv[4])
for i in range(a, b+1):
    pg = doc[i-1]; r = pg.rect
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(0,0,r.width*0.53,r.height*0.95)).save(os.path.join(out, f'c{i:03d}L.png'))
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(r.width*0.47,0,r.width,r.height*0.95)).save(os.path.join(out, f'c{i:03d}R.png'))
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(0,r.height*0.88,r.width,r.height)).save(os.path.join(out, f'c{i:03d}K.png'))
