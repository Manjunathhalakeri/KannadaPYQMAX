import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
ents=[e for e in t.split('\n=== ') if e.strip()]
print('entries',len(ents))
for e in ents:
    L=e.strip().split('\n'); gid=L[0].replace('=== ','').split('|')[0]
    opts={m.group(1):m.group(2) for l in L for m in [re.match(r'^\(([A-E])\) (.*)$',l)] if m}
    ans=[l for l in L if l.startswith('ANS: ')]
    ok=len(opts) in (4,5) and len(ans)==1
    if ok:
        m=re.match(r'^ANS: \(([A-E])\) (.*)$',ans[0]); ok=m and opts.get(m.group(1))==m.group(2)
    ok=ok and any(l.startswith('E: ') for l in L)
    bad=[l for l in L if not re.match(r'^(\([A-E]\) |ANS: )',l) and re.search(r'\([A-Z]\)',l)]
    mn=[l for l in L if l.startswith('T: ')]
    pipe=any('|' in p.split('**Mnemonic:**')[1] for l in mn for p in l.split(' || ') if '**Mnemonic:**' in p)
    print(gid,ok,bad,pipe)
