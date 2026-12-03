import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n\s*\n(?==== )',t.strip())]
print('entries',len(ents), t.count('\n=== ')+ (1 if t.startswith('=== ') else 0))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts={}
    for l in L:
        m=re.match(r'^\(([A-E])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
    ans=[l for l in L if l.startswith('ANS: ')]
    if len(opts) not in (4,5): print(gid,'opts',len(opts))
    if len(ans)!=1: print(gid,'ans count')
    else:
        m=re.match(r'^ANS: \(([A-E])\) (.*)$',ans[0])
        if not m or opts.get(m.group(1))!=m.group(2): print(gid,'ANS mismatch')
    if not any(l.startswith('E: ') for l in L): print(gid,'no E')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: |ಪ್ರತಿಪಾದನೆ \(A\)|ಕಾರಣ \(R\))',l): continue
        if re.search(r'\([A-Z]\)',l): print(gid,'cap bracket:',l[:60])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: print(gid,'pipe in mnemonic')
