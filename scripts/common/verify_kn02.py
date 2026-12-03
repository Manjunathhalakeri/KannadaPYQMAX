import re,sys,glob
M=sys.argv[1];K=sys.argv[2]
for s in 'DEG':
    src=open(f'{M}/src_{s}.txt',encoding='utf-8').read().split('\n')
    kn=[]
    for f in sorted(glob.glob(f'{K}/src_{s}_*.txt')):
        kn+=open(f,encoding='utf-8').read().split('\n')
    def cnt(L,p): return sum(1 for l in L if re.match(p,l))
    for name,p in [('===','=== '),('ANS','ANS: '),('opt',r'\([A-D]\) '),('E','E: '),('T','T: '),('S','S: '),('head',r'##')]:
        a,b=cnt(src,p),cnt(kn,p)
        print(s,name,a,b,'' if a==b else 'MISMATCH')
    print(s,'lines',len(src),len(kn))
    # headers identical
    print(s,'hdr same',[l for l in src if l.startswith('=== ')]==[l for l in kn if l.startswith('=== ')])
    # ANS equals option
    opts={}
    cur=None
    for i,l in enumerate(kn):
        m=re.match(r'\(([A-D])\) (.*)',l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r'ANS: \(([A-D])\) (.*)',l)
        if m:
            if opts.get(m.group(1))!=m.group(2): print('ANS MISMATCH',i+1,l)
            opts={}
    # ANS letter same as source
    sa=[l[:8] for l in src if l.startswith('ANS: ')]; ka=[l[:8] for l in kn if l.startswith('ANS: ')]
    print(s,'ANS letters',sa==ka)
    # T labels
    def labs(L): return [re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )',l) for l in L if l.startswith('T: ')]
    print(s,'T labels',labs(src)==labs(kn))
    # bold counts per entry
    def ents(L):
        out=[];c=[]
        for l in L:
            if l.startswith('=== '):
                if c: out.append(c)
                c=[]
            c.append(l)
        out.append(c);return out
    for a,b in zip(ents(src)[1:],ents(kn)[1:]):
        # per-line bold counts for E,T,S
        ea=[l.count('**')//2 for l in a if l[:2] in('E:','T:','S:')]
        eb=[l.count('**')//2 for l in b if l[:2] in('E:','T:','S:')]
        qa=re.findall(r'Q\{\{\w+\}\}',' '.join(a)); qb=re.findall(r'Q\{\{\w+\}\}',' '.join(b))
        if qa!=qb: print('QREF',a[0])
        if sum(ea)!=sum(eb): print('bold diff',a[0],ea,eb)
    txt='\n'.join(kn)
    print(s,'emdash',txt.count('\u2014'),'bad bracket',len(re.findall(r'\((?:[A-D])\)',re.sub(r'(?m)^(ANS: )?\([A-D]\) ','',txt))))
