import sys,re,glob
SP=sys.argv[1]
for stem in ['46_a','46_b','46_c','46_d']:
    src=open(f'{SP}/m07/src_{stem}.txt',encoding='utf-8').read().split('\n')
    kn=[]
    for f in sorted(glob.glob(f'{SP}/k07/src_{stem}_*.txt')):
        kn+=open(f,encoding='utf-8').read().split('\n')
    def cnt(L):
        return dict(hdr=sum(l.startswith('=== ') for l in L),ans=sum(l.startswith('ANS: ') for l in L),
            opt=sum(bool(re.match(r'\([A-D]\) ',l)) for l in L),E=sum(l.startswith('E: ') for l in L),
            T=sum(l.startswith('T: ') for l in L),S=sum(l.startswith('S: ') for l in L),h=sum(l.startswith('#') for l in L),
            bold=sum(l.count('**') for l in L)//2)
    cs,ck=cnt(src),cnt(kn)
    print(stem,'OK' if cs==ck else 'DIFF',cs,ck)
    # headers identical
    hs=[l for l in src if l.startswith('=== ')]; hk=[l for l in kn if l.startswith('=== ')]
    print(' hdr same',hs==hk)
    # ANS vs option
    opts={}
    for l in kn:
        m=re.match(r'\(([A-D])\) (.*)',l)
        if m: opts[m.group(1)]=m.group(2)
        if l.startswith('ANS: '):
            m=re.match(r'ANS: \(([A-D])\) (.*)',l)
            if opts.get(m.group(1))!=m.group(2): print(' ANS MISMATCH',l)
            opts={}
    # T labels
    for a,b in zip([l for l in src if l.startswith('T: ')],[l for l in kn if l.startswith('T: ')]):
        la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a); lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b)
        if la!=lb or a.count(' || ')!=b.count(' || '): print(' T label mismatch',b[:50])
    # per-entry bold & line count
    def ents(L):
        out=[];cur=None
        for l in L:
            if l.startswith('=== '): cur=[l];out.append(cur)
            elif cur is not None and l.strip(): cur.append(l)
        return out
    for a,b in zip(ents(src),ents(kn)):
        if len(a)!=len(b): print(' lines differ',a[0][:12])
        for x,y in zip(a,b):
            if x.count('**')!=y.count('**') and x[:2]==y[:2]: pass
    bad=[l for l in kn if '—' in l or '–' in l]
    print(' emdash',len(bad), 'brackets single cap', len(re.findall(r'\([A-D]\)',' '.join(l for l in kn if not re.match(r'\([A-D]\) |ANS: ',l)))))
