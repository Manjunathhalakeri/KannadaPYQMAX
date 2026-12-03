import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; i = int(sys.argv[2]); dpi = int(sys.argv[3])
pg = doc[i-1]; r = pg.rect; W, H = r.width, r.height
for nm, (x0, y0, x1, y1) in {'LT': (0, 0, .53, .5), 'LB': (0, .47, .53, .97), 'RT': (.47, 0, 1, .5), 'RB': (.47, .47, 1, .97)}.items():
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0*W, y0*H, x1*W, y1*H)).save(os.path.join(out, f'q{i:03d}{nm}.png'))
