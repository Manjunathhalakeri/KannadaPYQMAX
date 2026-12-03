import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; i = int(sys.argv[2]); dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 200
pg = doc[i-1]
for name, r in [('L1', (0, 40, 318, 450)), ('L2', (0, 430, 318, 842)), ('R1', (262, 40, 595, 450)), ('R2', (262, 430, 595, 842))]:
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(*r)).save(os.path.join(out, f'p{i:03d}{name}.png'))
