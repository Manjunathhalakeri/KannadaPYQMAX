import pymupdf,sys
d=pymupdf.open(r'C:\Users\SCL\Downloads\Modern History (2).pdf')
out=sys.argv[1]
for p in range(1,21):
    pg=d[p-1]; r=pg.rect
    for h,(y0,y1) in enumerate([(0,0.55),(0.45,1.0)]):
        clip=pymupdf.Rect(0,r.height*y0,r.width,r.height*y1)
        pg.get_pixmap(dpi=190,clip=clip).save(f"{out}\\p{p:03d}_{h}.png")
