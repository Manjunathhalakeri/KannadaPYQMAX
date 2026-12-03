import re,sys,glob
SP=sys.argv[1]
tot=0
for stem in ['193_c','194_a','194_b']:
    src=open(f'{SP}/m19/src_{stem}.txt',encoding='utf-8').read().split('\n')
    files=sorted(glob.glob(f'{SP}/k19/src_{stem}_[0-9][0-9].txt'))
    kn=[]
    for f in files: kn+=open(f,encoding='utf-8').read().split('\n')
    def cnt(lines):
        return dict(ent=sum(l.startswith('=== ') for l in lines),ans=sum(l.startswith('ANS: ') for l in lines),
          opt=sum(bool(re.match(r'\([A-D]\) ',l)) for l in lines),E=sum(l.startswith('E: ') for l in lines),
          T=sum(l.startswith('T: ') for l in lines),S=sum(l.startswith('S: ') for l in lines),
          H=sum(l.startswith('#') for l in lines))
    cs,ck=cnt(src),cnt(kn)
    print(stem,len(files),cs==ck,cs,ck if cs!=ck else '')
    tot+=ck['ent']
    # headers identical
    hs=[l for l in src if l.startswith('=== ')]; hk=[l for l in kn if l.startswith('=== ')]
    print(' headers same',hs==hk)
    # ANS vs option
    opts={};bad=0;cur=None
    for l in kn:
        if l.startswith('=== '): opts={}
        m=re.match(r'\(([A-D])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r'ANS: \(([A-D])\) (.*)$',l)
        if m and opts.get(m.group(1))!=m.group(2): bad+=1;print(' ANS mismatch',l[:50])
    # per-entry line structure
    def ent(lines):
        out=[];c=None
        for l in lines:
            if l.startswith('=== '): c=[l];out.append(c)
            elif c is not None and l.strip(): c.append(l)
        return out
    es,ek=ent(src),ent(kn)
    for a,b in zip(es,ek):
        pa=[l[:3] if re.match(r'(E|T|S): ',l) else ('O' if re.match(r'\([A-D]\) ',l) else ('A' if l.startswith('ANS') else 'x')) for l in a]
        pb=[l[:3] if re.match(r'(E|T|S): ',l) else ('O' if re.match(r'\([A-D]\) ',l) else ('A' if l.startswith('ANS') else 'x')) for l in b]
        if pa!=pb: print(' struct diff',a[0])
        # bold count / labels in T
        for la,lb in zip(a,b):
            if la.startswith('T: '):
                ta=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',la); tb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',lb)
                if ta!=tb or la.count(' || ')!=lb.count(' || '): print(' T diff',a[0])
        if len(a)==len(b):
          for la,lb in zip(a,b):
            if la.count('**')!=lb.count('**') and False: pass
    for l in kn:
        if '—' in l or '–' in l: print(' dash',l[:40])
        if re.search(r'\([A-D]\)',l) and not re.match(r'\([A-D]\) ',l) and not l.startswith('ಪ್ರತಿಪಾದನೆ (A)') and not l.startswith('ANS: ('): print(' paren',l[:60])
        if re.search(r'\*\*\*',l): print(' stars')
        if l.count('**')%2: print(' odd bold',l[:50])
        if l.count('!!')%2: print(' odd !!',l[:50])
        if re.search(r'Q\{\{',l): pass
print('total',tot)

