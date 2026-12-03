import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')][0]
doc=pymupdf.open(os.path.join(d,f))
p=int(sys.argv[1]); box=[float(x) for x in sys.argv[2:6]]; dpi=int(sys.argv[6]) if len(sys.argv)>6 else 220
out=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\img08c\z.png'
doc[p-1].get_pixmap(dpi=dpi,clip=pymupdf.Rect(*box)).save(out)
