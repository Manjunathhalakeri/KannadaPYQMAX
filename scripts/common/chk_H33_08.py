import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip()) if e.strip()]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts=[l for l in L if re.match(r'^\([A-E]\) ',l)]
    ans=[l for l in L if l.startswith('ANS: ')]
    es=[l for l in L if l.startswith('E: ')]
    ot=[o[4:] for o in opts]
    if len(opts) not in (4,5): print(gid,'opts',len(opts))
    if len(ans)!=1 or ans[0][9:] not in ot or not ans[0][5:9] in [o[:4] for o in opts]: print(gid,'ANS bad')
    elif ot[ord(ans[0][6])-65]!=ans[0][9:]: print(gid,'ANS letter mismatch')
    if not es: print(gid,'no E')
    for l in L[1:]:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): print(gid,'capbracket',l[:60])
    for l in L:
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: print(gid,'pipe in mnemonic')
            for part in l[3:].split(' || '):
                if not re.match(r'\*\*(Mnemonic|Elimination|Special point):\*\*',part): print(gid,'bad T label')
