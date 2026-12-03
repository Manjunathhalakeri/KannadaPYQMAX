import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and os.path.getsize(os.path.join(d,x))>250000000][0]
doc=pymupdf.open(os.path.join(d,f))
p=int(sys.argv[2]); b=[float(x) for x in sys.argv[3].split(',')]
doc[p-1].get_pixmap(dpi=int(sys.argv[4]),clip=pymupdf.Rect(*b)).save(sys.argv[1])
