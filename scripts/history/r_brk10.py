import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3]); mode = sys.argv[4] if len(sys.argv) > 4 else 'full'
os.makedirs(out, exist_ok=True)
for i in range(a, b+1):
    pg = doc[i-1]
    r = pg.rect
    if mode == 'full':
        print(i, r)
        pg.get_pixmap(dpi=110).save(os.path.join(out, f'p{i:03d}.png'))
    else:
        w, h = r.width, r.height
        pg.get_pixmap(dpi=165, clip=pymupdf.Rect(0, 0, w*0.52, h)).save(os.path.join(out, f'p{i:03d}L.png'))
        pg.get_pixmap(dpi=165, clip=pymupdf.Rect(w*0.47, 0, w, h)).save(os.path.join(out, f'p{i:03d}R.png'))
