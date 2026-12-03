import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\Modern History (2).pdf")
SP=sys.argv[1]
for n in range(101,122):
    p=d[n-1]
    print(n,p.rect)
    p.get_pixmap(dpi=130).save(SP+r"\png06\p%d.png"%n)
