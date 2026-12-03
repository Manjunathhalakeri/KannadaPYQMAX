import pymupdf, os
D=r"C:\Users\SCL\Downloads"
sc={"med":"Medieval History-1 (2).pdf","anc":"Ancient History.pdf","mod":"Modern History (2).pdf","brk":"\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae\u0cb8\u0ccd\u0ca4\u0ccd\u0cb0 \u0c87\u0ca4\u0cbf\u0cb9\u0cbe\u0cb8.pdf"}
for k,f in sc.items():
    d=pymupdf.open(os.path.join(D,f))
    for pg in (0,3):
        d[pg].get_pixmap(dpi=60).save("hist/pv_%s_%d.png"%(k,pg+1))
    print(k,len(d), d[0].rect)
