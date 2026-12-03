import re,glob,sys,io
SP=sys.argv[1]
stems=['231_a','231_b','232_a','232_b','233_a','233_b']
tot=0
for s in stems:
    src=open(f"{SP}/m23/src_{s}.txt",encoding='utf-8').read().split('\n')
    files=sorted(glob.glob(f"{SP}/k23/src_{s}_[0-9][0-9].txt"))
    kn=[]
    for f in files:
        t=open(f,encoding='utf-8').read()
        if '\r' in t: print('CR in',f)
        kn+=t.rstrip('\n').split('\n')+['']
    while kn and kn[-1]=='': kn.pop()
    src2=src[:]
    while src2 and src2[-1]=='': src2.pop()
    if len(kn)!=len(src2): print(s,'LINECOUNT',len(src2),len(kn))
    n=min(len(kn),len(src2))
    for i in range(n):
        a,b=src2[i],kn[i]
        # prefix check
        def pre(x):
            m=re.match(r'^(=== .*|### |## |\([A-D]\) |ANS: \([A-D]\) |E: |S: |T: )',x)
            return m.group(1) if m else ('BLANK' if x=='' else 'OTHER')
        pa,pb=pre(a),pre(b)
        if a.startswith('=== '):
            if a!=b: print(s,i+1,'HEADER DIFF',a,b)
        elif pa!=pb: print(s,i+1,'PREFIX',repr(pa),repr(pb),b[:50])
        if a.startswith('T: '):
            la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a)
            lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b)
            if la!=lb: print(s,i+1,'TIPLABELS',la,lb)
            if a.count(' || ')!=b.count(' || '): print(s,i+1,'SEP')
        if a.count('**')!=b.count('**'): print(s,i+1,'BOLD',a.count('**'),b.count('**'))
        if a.count('!!')!=b.count('!!'): print(s,i+1,'!!',a.count('!!'),b.count('!!'))
        if re.findall(r'\{\{[^}]*\}\}',a)!=re.findall(r'\{\{[^}]*\}\}',b): print(s,i+1,'Q refs')
    txt='\n'.join(kn)
    if '—' in txt or '–' in txt: print(s,'EMDASH')
    if re.search('[೦-೯]',txt): print(s,'KN DIGITS')
    # ANS vs option
    cur={}
    for i,l in enumerate(kn):
        m=re.match(r'^\(([A-D])\) (.*)$',l)
        if m: cur[m.group(1)]=m.group(2)
        if l.startswith('=== '): cur={}
        m=re.match(r'^ANS: \(([A-D])\) (.*)$',l)
        if m:
            if cur.get(m.group(1))!=m.group(2): print(s,i+1,'ANS MISMATCH',m.group(2)[:40])
    for i,l in enumerate(kn):
        if not l.startswith('(') and re.search(r'\([A-D]\)',l) and not l.startswith('ANS:'): print(s,i+1,'STRAY (X)',l[:60])
        if re.search(r'\([A-D]\)',l) and l.startswith('E:') or l.startswith('T:') and re.search(r'\([A-D]\)',l): print(s,i+1,'STRAY in E/T')
    c=lambda L,p: sum(1 for x in L if x.startswith(p))
    ce=lambda L: sum(1 for x in L if x.startswith('=== '))
    print(s,'entries',ce(src2),ce(kn),'ANS',c(src2,'ANS: '),c(kn,'ANS: '),'opts',sum(1 for x in src2 if re.match(r'^\([A-D]\) ',x)),sum(1 for x in kn if re.match(r'^\([A-D]\) ',x)),'E',c(src2,'E: '),c(kn,'E: '),'T',c(src2,'T: '),c(kn,'T: '),'S',c(src2,'S: '),c(kn,'S: '),'files',len(files))
    tot+=ce(kn)
print('total',tot)
