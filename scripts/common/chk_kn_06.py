import sys,re,glob,io
SP=sys.argv[1]; sys.stdout.reconfigure(encoding="utf-8")
for stem in ['32','33','34']:
    s=io.open(f'{SP}/m06/src_{stem}.txt',encoding='utf-8').read().split('\n')
    k=[]
    for f in sorted(glob.glob(f'{SP}/k06/src_{stem}_*.txt')):
        k+=io.open(f,encoding='utf-8').read().split('\n')
    def cnt(L):
        return dict(hdr=sum(1 for l in L if l.startswith('=== ')),ans=sum(1 for l in L if l.startswith('ANS: ')),
          opt=sum(1 for l in L if re.match(r'\([A-D]\) ',l)),E=sum(1 for l in L if l.startswith('E: ')),
          T=sum(1 for l in L if l.startswith('T: ')),S=sum(1 for l in L if l.startswith('S: ')),
          head=sum(1 for l in L if l.startswith('#')),lines=len([l for l in L if l.strip()]))
    print(stem,cnt(s),cnt(k))
    # header identity
    hs=[l for l in s if l.startswith('=== ')]; hk=[l for l in k if l.startswith('=== ')]
    print(' hdr same',hs==hk)
    # ANS vs option
    opts={}
    bad=0
    for i,l in enumerate(k):
        m=re.match(r'\(([A-D])\) (.*)',l)
        if m: opts[m.group(1)]=m.group(2)
        if l.startswith('=== '): opts={}
        m=re.match(r'ANS: \(([A-D])\) (.*)',l)
        if m and opts.get(m.group(1))!=m.group(2): bad+=1; print(' ANS mismatch',l)
    # T labels
    for a,b in zip([l for l in s if l.startswith('T: ')],[l for l in k if l.startswith('T: ')]):
        la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a); lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b)
        if la!=lb or a.count(' || ')!=b.count(' || '): print(' T label mismatch',b[:60])
    # bold parity
    for i,l in enumerate(k):
        if l.count('**')%2: print(' odd bold',l[:70])
    # stray (A)-(D)
    for l in k:
        if not re.match(r'\([A-D]\) ',l) and not l.startswith('ANS: '):
            if re.search(r'\([A-D]\)',l): print(' stray',l[:80])
        if '—' in l or '–' in l: print(' dash',l[:60])
    # bold counts per line
    sb=[l.count('**') for l in s if l.startswith(('E: ','T: '))]; kb=[l.count('**') for l in k if l.startswith(('E: ','T: '))]
    print(' bold diffs',[(i,a,b) for i,(a,b) in enumerate(zip(sb,kb)) if a!=b])

