import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip())]
print('entries',len(ents), t.count('\n=== ')+ (1 if t.startswith('=== ') else 0))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts=[l for l in L if re.match(r'^\([A-E]\) ',l)]
    ans=[l for l in L if l.startswith('ANS: ')]
    E=[l for l in L if l.startswith('E: ')]
    ot=[o[4:] for o in opts]
    bad=[]
    if len(opts) not in (4,5): bad.append('opts%d'%len(opts))
    if len(ans)!=1 or ans[0][5:] not in opts: bad.append('ans')
    if not E: bad.append('E')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): bad.append('capbr:'+l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: bad.append('pipe')
    if bad: print(gid,bad)
print('done')