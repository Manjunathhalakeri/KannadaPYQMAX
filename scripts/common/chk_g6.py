import re,sys,glob,os
SP=sys.argv[1]
S=SP+'/parts19'; M=SP+'/m19'
tot={'M':0,'X':0,'F':0,'N':0}; nb=0
for stem in ['195_a','195_b','195_c','199_a','199_b']:
    src=open(f'{S}/src_{stem}.txt',encoding='utf-8').read()
    ents={}
    cur=None
    for ln in src.split('\n'):
        m=re.match(r'=== (\S+) \|',ln)
        if m: cur=m.group(1); ents[cur]=[]; continue
        if cur and ln.startswith('E:'): ents[cur].append(ln[2:].strip())
    tips=open(f'{M}/tips_{stem}.txt',encoding='utf-8-sig').read().split('\n')
    seen=set()
    for ln in tips:
        if not ln.strip(): continue
        p=[x.strip() for x in ln.split('|')]
        if p[0] not in ents: print('BAD ID',ln[:30]); continue
        seen.add(p[0])
        if p[1] not in 'MXFN': print('BAD TYPE',ln[:30])
        tot[p[1]]+=1
        t='|'.join(p[2:]) if len(p)>2 else ''
        if p[1]!='N':
            w=len(t.split())
            lim={'M':30,'X':36,'F':30}[p[1]]
            if w>lim: print('LONG',p[0],p[1],w)
            if '—' in t or '–' in t: print('EMDASH',p[0])
            if re.search(r'\([A-Z]\)',t): print('CAPPAREN',p[0])
        if len(p)>3: print('PIPE',p[0])
    for i in ents:
        if i not in seen: print('MISSING',i)
    bl=open(f'{M}/bold_{stem}.txt',encoding='utf-8-sig').read().split('\n')
    for ln in bl:
        if not ln.strip(): continue
        id_,rest=ln.split('|',1); id_=id_.strip()
        if id_ not in ents: print('BADB',id_); continue
        nb+=1
        phr=[x.strip() for x in rest.split(';;')]
        if not 1<=len(phr)<=3: print('NPHR',id_)
        for ph in phr:
            n=len(ph.split())
            if not 3<=n<=14: print('WORDS',id_,n,ph)
            ok=False
            for e in ents[id_]:
                i=e.find(ph)
                if i>=0:
                    ok=True
                    # check bold spans
                    for m in re.finditer(r'\*\*.*?\*\*',e):
                        if i<m.end() and i+len(ph)>m.start(): print('OVERLAPBOLD',id_,ph)
            if not ok: print('NOTFOUND',id_,ph)
print(tot,nb)
