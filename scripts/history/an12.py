import pymupdf,json,io,sys,re; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Modern History PYQs.pdf')
R=[json.loads(l) for l in io.open('raw/cseX.jsonl',encoding='utf-8')]
def lines_of(p):
    out=[]
    for b in d[p-1].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            out.append((l['bbox'][1],t))
    return out
for r in R:
    p=r['page']; ref=r['ref']
    ls=lines_of(p)
    qy=None
    for y,t in ls:
        if re.match(r'^%s\.'%ref,t): qy=y;break
    if qy is None: continue
    ay=None;endp=p
    for y,t in ls:
        if y>=qy and re.match(r'^Ans',t): ay=y;break
    imgs=[]
    if ay is None:
        endp=p+1; ls2=lines_of(p+1)
        for y,t in ls2:
            if re.match(r'^Ans',t): ay=y;break
        imgs+= [ (p,im['bbox']) for im in d[p-1].get_image_info() if im['bbox'][1]>=qy-5]
        imgs+= [ (p+1,im['bbox']) for im in d[p].get_image_info() if im['bbox'][1]<=(ay or 9999)]
    else:
        imgs+= [ (p,im['bbox']) for im in d[p-1].get_image_info() if qy-5<=im['bbox'][1]<=ay]
    if imgs: print(ref,p,r['stem'][:70].replace('\n',' / '),[ (a,tuple(round(v) for v in b)) for a,b in imgs])
