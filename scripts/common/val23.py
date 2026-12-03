import re,sys,glob,os
SP=sys.argv[1]
stems="231_a 231_b 232_a 232_b 233_a 233_b".split()
M={'M':0,'X':0,'F':0,'N':0}
bolded=0;allids=[]
for st in stems:
    src=open(f"{SP}/parts23/src_{st}.txt",encoding='utf-8').read()
    ents={}
    cur=None
    for ln in src.splitlines():
        m=re.match(r'=== (\S+) \|',ln)
        if m: cur=m.group(1); ents[cur]=[]; continue
        if cur and ln.startswith('E:'): ents[cur].append(ln[2:].strip())
    ids=list(ents); allids+=ids
    tl=open(f"{SP}/m23/tips_{st}.txt",encoding='utf-8').read().splitlines()
    seen=[]
    for ln in tl:
        p=ln.split(' | ')
        if len(p)<3 and not ln.rstrip().endswith('|'): print('BAD tip',st,ln[:50]);continue
        i=ln.split(' |')[0].strip(); t=ln.split(' | ')[1].strip() if ' | ' in ln else 'N'
        t=ln.split(' |')[1].strip()
        seen.append(i); M[t]+=1
        txt=ln.split(' | ',2)[2] if t!='N' else ''
        if '|' in txt or '\u2014' in txt or re.search(r'\([A-D]\)',txt): print('BAD chars',i)
        if t!='N' and len(txt.split())>42: print('LONG',i,len(txt.split()))
    for i in ids:
        if i not in seen: print('MISSING tip',i)
    for i in seen:
        if i not in ids: print('EXTRA tip',i)
    if [x for x in seen]!=sorted(seen,key=lambda x:ids.index(x)): print('ORDER',st)
    bl=open(f"{SP}/m23/bold_{st}.txt",encoding='utf-8').read().splitlines()
    for ln in bl:
        i,rest=ln.split(' | ',1)
        if i not in ids: print('bold bad id',i);continue
        bolded+=1
        full=' '.join(ents[i])
        # bold spans
        spans=[(m.start(),m.end()) for m in re.finditer(r'\*\*.+?\*\*',full)]
        for ph in rest.split(' ;; '):
            n=len(ph.split())
            if n<3 or n>14: print('WORDS',i,n,ph)
            if '**' in ph: print('HAS**',i)
            pos=-1; ok=False
            for lineE in ents[i]:
                k=lineE.find(ph)
                if k>=0:
                    ok=True
                    sp=[(m.start(),m.end()) for m in re.finditer(r'\*\*.+?\*\*',lineE)]
                    for a,b in sp:
                        if k<b and k+len(ph)>a: print('OVERLAP',i,ph)
            if not ok: print('NOTFOUND',i,ph)
print(M,'bold entries',bolded,'n',len(allids),len(set(allids)))
