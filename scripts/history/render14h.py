import os,sys,pymupdf,time,gc
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0')]
doc=pymupdf.open(os.path.join(d,f[0]))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    pg=doc[p-1]; r=pg.rect
    for side,clip in (('L',pymupdf.Rect(0,40,r.width*0.53,r.height)),('R',pymupdf.Rect(r.width*0.46,40,r.width,r.height))):
        fn=os.path.join(out,f'p{p}{side}.png')
        if os.path.exists(fn): continue
        for t in range(5):
            try: pg.get_pixmap(dpi=165,clip=clip).save(fn); break
            except Exception: gc.collect(); time.sleep(2)
print('ok')
