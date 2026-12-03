import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
out=sys.argv[1]
for p in range(61,81):
    pg=d[p-1]
    if p==61: print(pg.rect)
    pg.get_pixmap(dpi=130).save(f"{out}\\p{p}.png")
