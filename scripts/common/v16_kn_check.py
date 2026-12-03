import re,sys,glob
SP=sys.argv[1]
def load(paths):
    L=[]
    for p in paths:
        L+=open(p,encoding='utf-8').read().split('\n')
    return L
def stats(L):
    d={'hdr':0,'ans':0,'opt':0,'E':0,'T':0,'S':0,'blank':0}
    for l in L:
        if l.startswith('=== '): d['hdr']+=1
        elif l.startswith('ANS: '): d['ans']+=1
        elif re.match(r'\([A-D]\) ',l): d['opt']+=1
        elif l.startswith('E: '): d['E']+=1
        elif l.startswith('T: '): d['T']+=1
        elif l.startswith('S: '): d['S']+=1
    return d
for stem in ['163_b','164_a','164_b']:
    src=open(f'{SP}/m16/src_{stem}.txt',encoding='utf-8').read().split('\n')
    ks=sorted(glob.glob(f'{SP}/k16/src_{stem}_[0-9][0-9].txt'))
    k=load(ks)
    print(stem,len(ks),stats(src),stats(k))
    # per entry checks
    sh=[i for i,l in enumerate(src) if l.startswith('=== ')]
    kh=[i for i,l in enumerate(k) if l.startswith('=== ')]
    assert [src[i] for i in sh]==[k[i] for i in kh],'headers differ'
    def ents(L,h):
        out=[]
        for a,b in zip(h,h[1:]+[len(L)]):
            out.append(L[a:b])
        return out
    for es,ek in zip(ents(src,sh),ents(k,kh)):
        id_=es[0]
        def sig(e):
            s=[]
            for l in e:
                m=re.match(r'(\([A-D]\) |ANS: \(.\) |E: |S: |T: |=== )',l)
                s.append(m.group(1)[:3] if m else 'x')
            while s and s[-1]=='x': s.pop()
            return s
        if sig(es)!=sig(ek): print('SIG DIFF',id_,sig(es),sig(ek))
        opts={re.match(r'\(([A-D])\) (.*)',l).group(1):re.match(r'\(([A-D])\) (.*)',l).group(2) for l in ek if re.match(r'\([A-D]\) ',l)}
        for l in ek:
            m=re.match(r'ANS: \(([A-D])\) (.*)',l)
            if m and opts.get(m.group(1))!=m.group(2): print('ANS MISMATCH',id_)
        # T labels
        for l,ls in zip([x for x in ek if x.startswith('T: ')],[x for x in es if x.startswith('T: ')]):
            a=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',ls); b=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',l)
            if a!=b or ls.count(' || ')!=l.count(' || '): print('T DIFF',id_)
        # bold count & Q refs
        if sum(x.count('**') for x in es) and abs(sum(x.count('**') for x in es)-sum(x.count('**') for x in ek))>0: print('BOLD cnt',id_,sum(x.count('**') for x in es),sum(x.count('**') for x in ek))
        # bad (A) in non-option
        for l in ek:
            if not re.match(r'(\([A-D]\) |ANS: )',l) and re.search(r'\([A-D]\)',l): print('CAP PAREN',id_,l[:50])
        if any('—' in l for l in ek): print('EMDASH',id_)
        if any('!!' in l for l in es)!=any('!!' in l for l in ek): print('!! DIFF',id_)
    if len(k)>0 and k[-1]=='': print('ends with blank')
