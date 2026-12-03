import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
p=int(sys.argv[1]); x0,y0,x1,y1=[float(v) for v in sys.argv[2:6]]; name=sys.argv[6]
pg=d[p-1]; r=pg.rect
# fractions of page
clip=pymupdf.Rect(r.width*x0,r.height*y0,r.width*x1,r.height*y1)
pg.get_pixmap(dpi=200,clip=clip).save(sys.argv[7] if len(sys.argv)>7 else name)
