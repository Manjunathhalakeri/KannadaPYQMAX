import re,sys
S,M=sys.argv[1],sys.argv[2]
tot={'M':0,'X':0,'F':0,'N':0}; bold=0
for stem in ['156_b','159_a','159_b']:
    src=open(f'{S}/src_{stem}.txt',encoding='utf-8').read()
    ents={}
    cur=None
    for ln in src.split('\n'):
        m=re.match(r'=== (\S+) \|',ln)
        if m: cur=m.group(1); ents[cur]=[]; continue
        if cur and ln.startswith('E:'): ents[cur].append(ln[2:].strip())
    tips=open(f'{M}/tips_{stem}.txt',encoding='utf-8').read().split('\n')
    seen=[]
    for ln in tips:
        if not ln.strip(): continue
        p=ln.split(' | ')
        if len(p)<2 and ln.endswith('|'): p=ln.rstrip('|').strip().split(' | ')+['']
        parts=ln.split('|')
        id_=parts[0].strip(); k=parts[1].strip()
        txt='|'.join(parts[2:]).strip()
        if len(parts)!=3: print('BAD pipes',stem,ln)
        if id_ not in ents: print('unknown id',id_)
        seen.append(id_); tot[k]+=1
        if '—' in ln or '–' in ln: print('dash',ln)
        if re.search(r'\([A-Z]\)',ln): print('capbracket',ln)
        wc=len(re.sub(r'\*\*','',txt).split())
        if k in 'MF' and wc>32: print('long',id_,wc)
        if k=='X' and wc>40: print('longX',id_,wc)
    miss=[i for i in ents if i not in seen]
    if miss: print('missing',stem,miss)
    bl=open(f'{M}/bold_{stem}.txt',encoding='utf-8').read().split('\n')
    for ln in bl:
        if not ln.strip(): continue
        id_,rest=ln.split(' | ',1)
        if id_ not in ents: print('bold unknown',id_)
        bold+=1
        for ph in rest.split(' ;; '):
            ph=ph.strip()
            n=len(ph.split())
            if n<3 or n>14: print('wc',id_,n,ph)
            if '**' in ph: print('star',id_)
            found=False
            for e in ents[id_]:
                # check phrase occurs and not within bold
                for m in re.finditer(re.escape(ph),e):
                    pre=e[:m.start()]; seg=e[m.start():m.end()]
                    if pre.count('**')%2==0 and '**' not in seg: found=True
            if not found: print('NOTFOUND',id_,ph)
print(tot,bold)
