import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in re.split(r'\n(?==== )',t.strip()) if e.strip()]
print('entries',len(ents))
for e in ents:
    L=e.split('\n'); gid=L[0]
    opts={}
    for l in L:
        m=re.match(r'^\(([A-E])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
    ans=[l for l in L if l.startswith('ANS: ')]
    errs=[]
    if len(opts) not in (4,5): errs.append('opts%d'%len(opts))
    if len(ans)!=1: errs.append('ans count')
    else:
        m=re.match(r'^ANS: \(([A-E])\) (.*)$',ans[0])
        if not m or opts.get(m.group(1))!=m.group(2): errs.append('ans mismatch')
    if not any(l.startswith('E: ') for l in L): errs.append('noE')
    for l in L:
        if re.match(r'^\([A-E]\) ',l) or l.startswith('ANS:'): continue
        s=re.sub(r'(ಪ್ರತಿಪಾದನೆ \(A\)|ಕಾರಣ \(R\))','',l)
        if re.search(r'\([A-Z]\)',s): errs.append('capbracket: '+l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: errs.append('pipe in mnemonic')
    if errs: print(gid,errs)
