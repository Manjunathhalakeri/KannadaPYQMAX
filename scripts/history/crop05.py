import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
p,x0,y0,x1,y1=map(float,sys.argv[1:6]); f=72/130
pg=d[int(p)-1]
pg.get_pixmap(dpi=220,clip=pymupdf.Rect(x0*f,y0*f,x1*f,y1*f)).save(sys.argv[6])
