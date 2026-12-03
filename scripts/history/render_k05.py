import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3])
for i in range(a, b+1):
    pg = doc[i-1]
    pg.get_pixmap(dpi=200, clip=pymupdf.Rect(0, 30, 320, 842)).save(os.path.join(out, f'p{i:03d}L.png'))
    pg.get_pixmap(dpi=200, clip=pymupdf.Rect(255, 30, 595, 842)).save(os.path.join(out, f'p{i:03d}R.png'))

