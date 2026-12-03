import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
p = os.path.join(d, fs[0])
doc = pymupdf.open(p)
out = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3]); dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 130
print(len(doc), doc[0].rect)
for i in range(a, b+1):
    pg = doc[i-1]
    pg.get_pixmap(dpi=dpi).save(os.path.join(out, f'p{i:03d}.png'))
    print(i, pg.rect)
