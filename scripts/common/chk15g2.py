import re,sys
SP=sys.argv[1]
for stem in ['151_c','151_d']:
    src=open(f'{SP}/parts15/src_{stem}.txt',encoding='utf-8').read()
    ents={}
    for blk in re.split(r'\n(?==== )',src):
        m=re.match(r'=== (\S+) \|',blk)
        if m: ents[m.group(1)]=[l[2:].strip() for l in blk.split('\n') if l.startswith('E:')]
    ids=list(ents)
    # tips
    tips=[l for l in open(f'{SP}/m15/tips_{stem}.txt',encoding='utf-8').read().splitlines() if l.strip()]
    seen=[l.split(' | ')[0] for l in tips]
    print(stem,'missing tips',set(ids)-set(seen),'extra',set(seen)-set(ids))
    for l in tips:
        p=l.split(' | ')
        if '|' in ' | '.join(p[2:]) or '—' in l or re.search(r'\([A-D]\)',' | '.join(p[2:])): print('BAD',l)
        if len(p)>2 and len(p[2].split())>40: print('LONG',l)
    cnt={}
    for l in tips:
        k=l.split(' | ')[1].strip(); cnt[k]=cnt.get(k,0)+1
    print(cnt)
    nb=0
    for l in open(f'{SP}/m15/bold_{stem}.txt',encoding='utf-8').read().splitlines():
        if not l.strip(): continue
        i,rest=l.split(' | ',1); nb+=1
        for ph in rest.split(' ;; '):
            n=len(ph.split())
            if not 3<=n<=14: print('WC',i,n,ph)
            if '**' in ph: print('STAR',i,ph)
            ok=False
            for e in ents[i]:
                for m in re.finditer(re.escape(ph),e):
                    spans=[(x.start(),x.end()) for x in re.finditer(r'\*\*.+?\*\*',e)]
                    if not any(m.start()<b and m.end()>a for a,b in spans): ok=True
            if not ok: print('NOTFOUND',i,ph)
    print('bold entries',nb)
