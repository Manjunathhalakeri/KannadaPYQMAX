import pymupdf, io, sys, collections
f=sys.argv[1]; out=sys.argv[2]
d=pymupdf.open(f); o=io.open(out,'w',encoding='utf-8'); cnt=collections.Counter()
for i,p in enumerate(d):
    o.write('=====PAGE %d=====\n'%(i+1))
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            s=''
            for sp in l['spans']:
                t=sp['text']
                if 'APS-DV' in sp['font'] or 'DVYG' in sp['font']:
                    s+='\u27e6'+t+'\u27e7'; cnt.update(t)
                else: s+=t
            if s.strip(): o.write(s+'\n')
io.open(out+'.freq','w',encoding='utf-8').write(''.join('%s %d\n'%(repr(c),n) for c,n in cnt.most_common()))
