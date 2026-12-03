import os, sys, pymupdf
d = r'C:\Users\SCL\Downloads'
fs = [f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc = pymupdf.open(os.path.join(d, fs[0]))
out = sys.argv[1]; dpi=int(sys.argv[4]) if len(sys.argv)>4 else 70
for i in range(int(sys.argv[2]), int(sys.argv[3])+1):
    doc[i-1].get_pixmap(dpi=dpi).save(os.path.join(out, f'f{i:03d}.png'))
