import os, sys, pymupdf
D = r'C:\Users\SCL\Downloads'
f = [x for x in os.listdir(D) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')]
if not f:
    f = [x for x in os.listdir(D) if x.endswith('.pdf') and 250e6 < os.path.getsize(os.path.join(D, x)) < 290e6]
doc = pymupdf.open(os.path.join(D, f[0]))
OUT = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_brk09'
p = int(sys.argv[1]); dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 220
pg = doc[p - 1]; r = pg.rect
W, H = r.width, r.height
parts = {'LT': (0, 0, W / 2 + 10, H * 0.52), 'LB': (0, H * 0.48, W / 2 + 10, H),
         'RT': (W / 2 - 10, 0, W, H * 0.52), 'RB': (W / 2 - 10, H * 0.48, W, H)}
for k, (a, b, c, d) in parts.items():
    pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(a, b, c, d)).save(os.path.join(OUT, f'q{p}{k}.png'))
print('ok')
