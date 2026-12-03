import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n\s*\n(?==== )',t.strip()) if e.strip()]
print('entries',len(ents),'headers',len(re.findall(r'(?m)^=== ',t)))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts=[l for l in L if re.match(r'^\([A-E]\) ',l)]
    ans=[l for l in L if l.startswith('ANS: ')]
    es=[l for l in L if l.startswith('E: ')]
    p=[]
    if len(opts) not in (4,5): p.append('opts%d'%len(opts))
    if len(ans)!=1 or ans[0][5:] not in opts: p.append('ans')
    if not es: p.append('noE')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): p.append('capbr:'+l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: p.append('pipe')
    if p: print(gid,p)
print('done')
