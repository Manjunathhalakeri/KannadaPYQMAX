import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and os.path.getsize(os.path.join(d,f)) > 250e6 and os.path.getsize(os.path.join(d,f)) < 290e6]
fs = [f for f in fs if f.startswith('\u0cac\u0ccd\u0cb0')] or fs
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3]); mode = sys.argv[4]
os.makedirs(out, exist_ok=True)
for i in range(a, b+1):
    pg = doc[i-1]; r = pg.rect; w, h = r.width, r.height
    if mode == 'full':
        print(i, r)
        pg.get_pixmap(dpi=90).save(os.path.join(out, f'p{i:03d}.png'))
    else:
        pg.get_pixmap(dpi=150, clip=pymupdf.Rect(0, 0, w*0.53, h)).save(os.path.join(out, f'p{i:03d}L.png'))
        pg.get_pixmap(dpi=150, clip=pymupdf.Rect(w*0.47, 0, w, h)).save(os.path.join(out, f'p{i:03d}R.png'))
