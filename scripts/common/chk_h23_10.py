import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip())]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); g=L[0]
    opts={}
    for l in L:
        m=re.match(r'^\(([A-E])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
    ans=[l for l in L if l.startswith('ANS: ')]
    if len(opts) not in (4,5): print(g,'opts',len(opts))
    if len(ans)!=1: print(g,'ans count');continue
    m=re.match(r'ANS: \(([A-E])\) (.*)$',ans[0])
    if not m or opts.get(m.group(1))!=m.group(2): print(g,'ans mismatch')
    if not any(l.startswith('E: ') for l in L): print(g,'no E')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): print(g,'capbracket',l[:60])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: print(g,'pipe in mnemonic')
