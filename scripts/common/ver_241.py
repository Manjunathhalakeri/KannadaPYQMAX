import sys,re,glob
SP=sys.argv[1]
def parse(text):
    return text.split('\n')
for stem in ['a','b']:
    src=open(f'{SP}/m24/src_241_{stem}.txt',encoding='utf-8').read().split('\n')
    kn=[]
    for f in sorted(glob.glob(f'{SP}/k24/src_241_{stem}_0*.txt')):
        kn+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
    def cnt(L):
        return dict(hdr=sum(l.startswith('=== ') for l in L),ans=sum(l.startswith('ANS: ') for l in L),
          opt=sum(bool(re.match(r'\([A-D]\) ',l)) for l in L),E=sum(l.startswith('E: ') for l in L),
          T=sum(l.startswith('T: ') for l in L),S=sum(l.startswith('S: ') for l in L))
    print(stem,cnt(src),cnt(kn))
    sh=[l for l in src if l.startswith('=== ')]; kh=[l for l in kn if l.startswith('=== ')]
    print('headers equal',sh==kh)
    # per-entry line structure
    def ent(L):
        out=[];cur=None
        for l in L:
            if l.startswith('=== '): cur=[l];out.append(cur)
            elif cur is not None and l.strip(): cur.append(l)
        return out
    se,ke=ent(src),ent(kn)
    for a,b in zip(se,ke):
        pa=[re.match(r'(\([A-D]\) |ANS: \(.\)|E: |S: |T: )',x) for x in a]
        ta=[(m.group(1) if m else '-') for m in pa]
        pb=[re.match(r'(\([A-D]\) |ANS: \(.\)|E: |S: |T: )',x) for x in b]
        tb=[(m.group(1) if m else '-') for m in pb]
        if ta!=tb: print('STRUCT MISMATCH',a[0],ta,tb)
        # ans vs option
        opts={m.group(1):m.group(2) for x in b for m in [re.match(r'\(([A-D])\) (.*)',x)] if m}
        for x in b:
            m=re.match(r'ANS: \(([A-D])\) (.*)',x)
            if m and opts.get(m.group(1))!=m.group(2): print('ANS MISMATCH',a[0])
        # tips labels
        for x,y in zip(a,b):
            if x.startswith('T: '):
                la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )',x); lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )',y)
                if la!=lb: print('TIP MISMATCH',a[0])
        # bold counts, Q refs
        if any(x.count('**')%2 for x in b): print('ODD BOLD',a[0])
    # stray (A) tokens
    for l in kn:
        if re.search(r'\([A-D]\)',l) and not re.match(r'(\([A-D]\) |ANS: )',l): print('STRAY',l[:60])
        if '—' in l: print('EMDASH',l[:40])
    allk='\n'.join(kn)
    print('bracketed single caps',re.findall(r'\((?:[A-D])\)',allk)[:0])
