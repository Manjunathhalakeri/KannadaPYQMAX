import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip())]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); g=L[0]
    opts=[l for l in L if re.match(r'^\([A-E]\) ',l)]
    ans=[l for l in L if l.startswith('ANS: ')]
    if len(opts) not in (4,5): print(g,'opts',len(opts))
    if len(ans)!=1 or ans[0][5:] not in opts: print(g,'ANS mismatch')
    if not any(l.startswith('E: ') for l in L): print(g,'no E')
    for l in L:
        if re.match(r'^\([A-E]\) ',l) or l.startswith('ANS: '): continue
        l2=l.replace('ಪ್ರತಿಪಾದನೆ (A):','').replace('ಕಾರಣ (R):','')
        if re.search(r'\([A-Z]\)',l2): print(g,'capbracket',l[:60])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: print(g,'pipe')
            for p in l[3:].split(' || '):
                if not re.match(r'\*\*(Mnemonic|Elimination|Special point):\*\*',p): print(g,'bad T part')