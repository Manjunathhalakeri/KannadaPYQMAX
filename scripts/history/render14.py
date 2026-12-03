import os,sys,pymupdf,time,gc
d=r'C:\Users\SCL\Downloads'
f=[x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('\u0cac\u0ccd\u0cb0')]
doc=pymupdf.open(os.path.join(d,f[0]))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
dpi=int(sys.argv[4]) if len(sys.argv)>4 else 110
for p in range(int(sys.argv[2]),int(sys.argv[3])+1):
    fn=os.path.join(out,f'p{p}.png')
    if os.path.exists(fn): continue
    for t in range(5):
        try:
            doc[p-1].get_pixmap(dpi=dpi).save(fn); break
        except Exception as e:
            gc.collect(); time.sleep(2)
    print(p, os.path.exists(fn))
