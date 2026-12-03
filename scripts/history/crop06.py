import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
n=int(sys.argv[1]); x0,y0,x1,y1=[float(v) for v in sys.argv[2:6]]
p=d[n-1]
W,H=p.rect.width,p.rect.height
clip=pymupdf.Rect(x0*W,y0*H,x1*W,y1*H)
p.get_pixmap(dpi=200,clip=clip).save(sys.argv[6])
