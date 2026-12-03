import re,sys
SP=sys.argv[1]
for st in ['206_a','206_b']:
    src=open(f'{SP}/parts20/src_{st}.txt',encoding='utf-8').read()
    ents={}
    for blk in re.split(r'(?m)^=== ',src)[1:]:
        id_=blk.split(' |')[0].strip()
        ents[id_]=[l[2:].strip() for l in blk.split('\n') if l.startswith('E:')]
    ids=list(ents)
    # bold
    seen=set()
    for l in open(f'{SP}/m20/bold_{st}.txt',encoding='utf-8'):
        l=l.strip()
        if not l: continue
        id_,rest=l.split(' | ',1); seen.add(id_)
        ps=rest.split(' ;; ')
        if not 1<=len(ps)<=3: print('count',id_)
        for p in ps:
            n=len(p.split())
            if not 3<=n<=14: print('words',id_,n,p)
            if '**' in p or '|' in p: print('marker',id_,p)
            ok=False
            for e in ents[id_]:
                i=e.find(p)
                if i>=0:
                    ok=True
                    # check overlap with bold spans
                    for m in re.finditer(r'\*\*.*?\*\*',e):
                        if i<m.end() and i+len(p)>m.start(): print('overlap',id_,p)
            if not ok: print('NOTFOUND',id_,p)
    # tips
    t={}
    for l in open(f'{SP}/m20/tips_{st}.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        parts=l.split(' | ',2)
        t.setdefault(parts[0],[]).append(parts[1])
        txt=parts[2] if len(parts)>2 else ''
        if '—' in l or '–' in l: print('dash',l[:20])
        if re.search(r'\([A-Z]\)',txt): print('cap',parts[0])
        if '|' in txt: print('pipe',parts[0])
        if len(txt.split())>40: print('long',parts[0],len(txt.split()))
    print(st,'missing',[i for i in ids if i not in t],'n',len(ids))
    from collections import Counter
    c=Counter(k for v in t.values() for k in v); print(c, 'bold entries',len(seen))
