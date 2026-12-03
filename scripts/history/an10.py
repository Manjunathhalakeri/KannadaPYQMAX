import pymupdf,json,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Modern History PYQs.pdf')
R=[json.loads(l) for l in io.open('raw/cseX.jsonl',encoding='utf-8')]
bypage={}
for r in R: bypage.setdefault(r['page'],[]).append(r['ref'])
imgp=[]
for i,p in enumerate(d,1):
    n=len([im for im in p.get_images(full=True)])
    if n: imgp.append((i,n,bypage.get(i)))
print(imgp)
import re
for r in R:
    if 'omitted' in r['expl'] or 'Note :' in r['expl']: print(r['ref'], re.findall(r'.{0,60}omitted.{0,200}',r['expl']))
