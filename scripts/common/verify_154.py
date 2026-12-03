import re,glob,sys
SP=sys.argv[1]
tot=0
for s in 'abc':
    src=open(f'{SP}/m15/src_154_{s}.txt',encoding='utf-8').read().split('\n')
    kn=''
    fs=sorted(glob.glob(f'{SP}/k15/src_154_{s}_[0-9][0-9].txt'))
    print(s,len(fs))
    for f in fs: kn+=open(f,encoding='utf-8').read()
    kl=kn.split('\n')
    def cnt(L,p): return sum(1 for l in L if re.match(p,l))
    for name,p in [('hdr',r'=== '),('ans',r'ANS: '),('opt',r'\([A-D]\) '),('E',r'E: '),('T',r'T: '),('S',r'S: '),('blank',r'^$'),('head',r'##')]:
        a,b=cnt(src,p),cnt(kl,p)
        print(' ',name,a,b,'' if a==b else 'MISMATCH')
    # header identical
    h1=[l for l in src if l.startswith('=== ')]; h2=[l for l in kl if l.startswith('=== ')]
    print('  hdr identical',h1==h2)
    # per-entry line structure
    def ents(L):
        out=[];cur=None
        for l in L:
            if l.startswith('=== '): cur=[l];out.append(cur)
            elif cur is not None: cur.append(l)
        return out
    es,ek=ents(src),ents(kl)
    for x,y in zip(es,ek):
        px=''.join(re.match(r'(\([A-D]\) |ANS: |E: |T: |S: |=== )',l).group(1)[0:2] if re.match(r'(\([A-D]\) |ANS: |E: |T: |S: |=== )',l) else 'x' for l in x)
        py_=''.join(re.match(r'(\([A-D]\) |ANS: |E: |T: |S: |=== )',l).group(1)[0:2] if re.match(r'(\([A-D]\) |ANS: |E: |T: |S: |=== )',l) else 'x' for l in y)
        if px!=py_: print('  STRUCT DIFF',x[0])
        # ANS vs option
        opts={m.group(1):m.group(2) for l in y for m in [re.match(r'\(([A-D])\) (.*)',l)] if m}
        for l in y:
            m=re.match(r'ANS: \(([A-D])\) (.*)',l)
            if m and opts.get(m.group(1))!=m.group(2): print('  ANS DIFF',y[0])
            if m:
                ms=[re.match(r'ANS: \(([A-D])\)',l2).group(1) for l2 in x if l2.startswith('ANS: ')]
                if ms[0]!=m.group(1): print('  ANS LETTER DIFF',y[0])
        # T labels
        for a,b in zip([l for l in x if l.startswith('T: ')],[l for l in y if l.startswith('T: ')]):
            la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a); lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b)
            if la!=lb or a.count(' || ')!=b.count(' || '): print('  T DIFF',y[0])
        # bold count
        for a,b in zip(x,y):
            if a.count('**')!=b.count('**'): print('  BOLD DIFF',y[0],a[:30]); break
        # Q refs, ASCII digits
        for l in y:
            if re.search(r'[\u0CE6-\u0CEF]',l) or '—' in l: print('  BADCHAR',y[0])
        # stray (A)-(D) outside option/ANS lines
        for l in y:
            if not re.match(r'(\([A-D]\) |ANS: )',l) and re.search(r'\([A-D]\)',l): print('  STRAY (X)',y[0]); break
    tot+=len(ek)
print('entries',tot)
