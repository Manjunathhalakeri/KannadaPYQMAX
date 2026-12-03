import re,sys
SP=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
stems=['234_a','235_a','23Z_a','23Z_b']
tot={'M':0,'X':0,'F':0,'N':0}
for st in stems:
    src=open(SP+r'\parts23\src_%s.txt'%st,encoding='utf-8').read()
    ents={}
    cur=None
    for ln in src.split('\n'):
        m=re.match(r'=== (\S+) \|',ln)
        if m: cur=m.group(1); ents[cur]=[]; continue
        if cur and ln.startswith('E:'): ents[cur].append(ln[2:].strip())
    tips=open(SP+r'\m23\tips_%s.txt'%st,encoding='utf-8').read().strip().split('\n')
    seen=[]
    for t in tips:
        p=[x.strip() for x in t.split('|')]
        if len(p)>3: print('PIPE',t)
        seen.append(p[0])
        if re.search(r'\([A-D]\)',t): print('CAPS',t)
        if '\u2014' in t: print('EM',t)
        if p[1] in tot: tot[p[1]]+=1 if p[1]!='N' else 1
        w=len(p[2].split()) if len(p)>2 else 0
        if (p[1]=='X' and w>40) or (p[1] in 'MF' and w>36): print('LONG',w,t[:40])
    print(st,'tip ids',len(set(seen)),'of',len(ents),set(ents)-set(seen))
    for b in open(SP+r'\m23\bold_%s.txt'%st,encoding='utf-8').read().strip().split('\n'):
        id_,rest=b.split(' | ',1)
        for ph in rest.split(' ;; '):
            n=len(ph.split())
            if n<3 or n>14: print('LEN',id_,n,ph)
            ok=False
            for e in ents[id_]:
                for m in re.finditer(re.escape(ph),e):
                    s,en=m.span()
                    # inside bold?
                    pre=e[:s].count('**')
                    if '**' not in ph and pre%2==0: ok=True
            if not ok: print('BAD',id_,ph)
print(tot)
