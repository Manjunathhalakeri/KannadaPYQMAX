import os,sys,pymupdf
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and os.path.getsize(os.path.join(d,x))>250000000][0]
doc=pymupdf.open(os.path.join(d,f))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
a,b=int(sys.argv[2]),int(sys.argv[3])
pages=list(range(a,b+1))
for i in range(0,len(pages),6):
    grp=pages[i:i+6]
    pix=[doc[p-1].get_pixmap(dpi=55) for p in grp]
    w=max(x.width for x in pix); h=max(x.height for x in pix)
    cols=3; rows=(len(pix)+2)//3
    big=pymupdf.Pixmap(pymupdf.csRGB,pymupdf.IRect(0,0,w*cols,h*rows),False); big.clear_with(255)
    for j,x in enumerate(pix):
        if x.alpha: x=pymupdf.Pixmap(x,0)
        x.set_origin((j%3)*w,(j//3)*h); big.copy(x,x.irect)
    big.save(os.path.join(out,f'g{grp[0]:03d}.png'))
print(doc.page_count)
