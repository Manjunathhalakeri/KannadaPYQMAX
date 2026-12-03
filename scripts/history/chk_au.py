import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip()) ]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); g=L[0]
    opts={m.group(1):m.group(2) for l in L for m in [re.match(r'^\(([A-E])\) (.*)$',l)] if m}
    ans=[l for l in L if l.startswith('ANS: ')]
    E=[l for l in L if l.startswith('E: ')]
    errs=[]
    if len(opts) not in (4,5): errs.append('opts%d'%len(opts))
    if len(ans)!=1: errs.append('ans')
    else:
        m=re.match(r'ANS: \(([A-E])\) (.*)$',ans[0])
        if not m or opts.get(m.group(1))!=m.group(2): errs.append('ansmismatch')
    if not E: errs.append('noE')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): errs.append('capbr:'+l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: errs.append('pipe')
    if errs: print(g,errs)
