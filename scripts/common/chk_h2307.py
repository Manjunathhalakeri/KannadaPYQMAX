import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip()) ]
print('entries',len(ents))
for e in ents:
    L=e.strip().split('\n'); g=L[0]
    opts=[l for l in L if re.match(r'^\([A-E]\) ',l)]
    ans=[l for l in L if l.startswith('ANS: ')]
    E=[l for l in L if l.startswith('E: ')]
    errs=[]
    if len(opts) not in (4,5): errs.append('opts%d'%len(opts))
    if len(ans)!=1 or ans[0][5:] not in opts: errs.append('ans')
    if not E: errs.append('E')
    for l in L:
        if l in opts or l.startswith('ANS: '): continue
        if re.search(r'\([A-Z]\)',l): errs.append('capbr:'+l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if not re.match(r'\*\*(Mnemonic|Elimination|Special point):\*\* ',p): errs.append('Tlabel')
    if errs: print(g,errs)
