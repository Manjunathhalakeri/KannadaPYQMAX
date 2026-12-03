import re,sys
S=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\parts19"
M=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\m19"
cnt={'M':0,'X':0,'F':0,'N':0}; bold=0; tot=0
for st in ['193_c','194_a','194_b']:
    E={};ids=[];cur=None
    for l in open(f"{S}\\src_{st}.txt",encoding='utf8').read().split('\n'):
        m=re.match(r'=== (\S+) \|',l)
        if m: cur=m.group(1);ids.append(cur);E[cur]=[]
        elif l.startswith('E: ') and cur: E[cur].append(l[3:])
    tot+=len(ids); seen=set()
    for l in open(f"{M}\\tips_{st}.txt",encoding='utf8').read().strip().split('\n'):
        m=re.match(r'^(\S+) \| ([MXFN]) \|( (.*))?$',l)
        if not m: print("BADFMT",l);continue
        seen.add(m.group(1)); cnt[m.group(2)]+=1; t=m.group(4) or ''
        if '|' in t or '—' in t or re.search(r'\([A-Z]\)',t): print("BAD",l)
        if len(t.split())>38: print("LONG",m.group(1),len(t.split()))
        if m.group(2)=='N' and t: print("Ntext",l)
        if m.group(2)!='N' and not t: print("empty",l)
    for i in ids:
        if i not in seen: print("MISSING",i)
    order=[l.split(' ')[0] for l in open(f"{M}\\tips_{st}.txt",encoding='utf8').read().strip().split('\n')]
    for l in open(f"{M}\\bold_{st}.txt",encoding='utf8').read().strip().split('\n'):
        id_,rest=l.split(' | ',1)
        if id_ not in E: print("BADID",id_);continue
        bold+=1
        phs=rest.split(' ;; ')
        if len(phs)>3: print("MANY",id_)
        for ph in phs:
            wc=len(ph.split())
            if wc<3 or wc>14: print("WC",id_,wc,ph)
            found=False
            for e in E[id_]:
                ix=e.find(ph)
                if ix>=0:
                    found=True
                    if e[:ix].count('**')%2==1 or '**' in ph: print("INBOLD",id_,ph)
            if not found: print("NOTFOUND",id_,ph)
print(tot,cnt,bold)
