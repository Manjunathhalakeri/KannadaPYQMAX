import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip())]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts={}
    for l in L:
        m=re.match(r'^\(([A-E])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
    ans=[l for l in L if l.startswith('ANS: ')]
    ok=len(opts) in (4,5) and len(ans)==1
    if ans:
        m=re.match(r'^ANS: \(([A-E])\) (.*)$',ans[0]); ok=ok and m and opts.get(m.group(1))==m.group(2)
    ok=ok and any(l.startswith('E: ') for l in L)
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )',l): continue
        if re.search(r'\([A-Z]\)',l): print('CAPBR',gid,l[:60]); ok=False
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: print('PIPE',gid); ok=False
    if not ok: print('BAD',gid,len(opts),len(ans))
