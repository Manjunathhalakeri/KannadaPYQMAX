import os,pymupdf
d=r'C:\Users\SCL\Downloads'
fs=[f for f in os.listdir(d) if f.endswith('.pdf') and f.startswith('ಬ್ರಹ್ಮ')]
doc=pymupdf.open(os.path.join(d,fs[0]))
pg=doc[167]; r=pg.rect; print(r)
pg.get_pixmap(dpi=220,clip=pymupdf.Rect(0,r.height*0.86,r.width,r.height)).save(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img_brk06\k168.png')
