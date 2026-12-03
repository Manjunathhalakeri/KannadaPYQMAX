import pymupdf, os
D=r"C:\Users\SCL\Downloads"
f="\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae\u0cb8\u0ccd\u0ca4\u0ccd\u0cb0 \u0c87\u0ca4\u0cbf\u0cb9\u0cbe\u0cb8.pdf"
d=pymupdf.open(os.path.join(D,f))
for pg in (2,20,150,300,440,480):
    d[pg].get_pixmap(dpi=70).save("hist/pvb_%d.png"%(pg+1))
