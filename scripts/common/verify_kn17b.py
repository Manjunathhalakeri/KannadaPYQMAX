import re,glob,sys,os
sys.stdout.reconfigure(encoding='utf-8')
SP=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
M=SP+r"\m17b"; K=SP+r"\k17b"
def kind(l):
    if l.startswith('### ') or l.startswith('## '): return 'H'
    if l.startswith('=== '): return 'ID'
    if re.match(r'\([A-D]\) ',l): return l[:3]
    for p in ('ANS: ','E: ','S: ','T: '):
        if l.startswith(p): return p.strip()
    if l.strip()=='' : return 'blank'
    return 'stem'
tot=0
for stem in ["17A_c","17B_a","17B_b","17B_c"]:
    src=open(f"{M}\\src_{stem}.txt",encoding='utf-8').read().split('\n')
    files=sorted(glob.glob(f"{K}\\src_{stem}_*.txt"))
    kn=[]
    for f in files:
        kn+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
    while kn and kn[-1]=='': kn.pop()
    while src and src[-1]=='': src.pop()
    print(stem,len(files),'files; src lines',len(src),'kn lines',len(kn))
    if len(src)!=len(kn): print(' LINE COUNT MISMATCH')
    n=min(len(src),len(kn))
    opts={}
    for i in range(n):
        s,k=src[i],kn[i]
        if kind(s)!=kind(k): print(' KIND mismatch line',i+1,kind(s),kind(k),k[:50]); continue
        kd=kind(s)
        if kd=='ID' and s!=k: print(' ID differs',i+1)
        if kd in('(A)','(B)','(C)','(D)'): opts[kd[1]]=k[4:]
        if kd=='ANS:':
            m=re.match(r'ANS: \(([A-D])\) (.*)',k); sm=re.match(r'ANS: \(([A-D])\) (.*)',s)
            if m.group(1)!=sm.group(1): print(' ANS letter differs',i+1)
            if opts.get(m.group(1))!=m.group(2): print(' ANS text != option',i+1)
        if kd=='T:':
            lab=lambda x: re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',x)
            if lab(s)!=lab(k): print(' T labels',i+1)
            if s.count(' || ')!=k.count(' || '): print(' T sep',i+1)
        if s.count('**')!=k.count('**'): print(' bold count',i+1,s.count('**'),k.count('**'))
        if s.count('!!')!=k.count('!!'): print(' !! count',i+1)
        if re.findall(r'Q\{\{.*?\}\}',s)!=re.findall(r'Q\{\{.*?\}\}',k): print(' Qref',i+1)
        if kd not in('(A)','(B)','(C)','(D)','ANS:'):
            if re.search(r'\([A-D]\)',k) and not k.startswith('ಪ್ರತಿಪಾದನೆ (A):'): print(' stray (X)',i+1,k[:60])
        if '\u2014' in k or '\u2013' in k: print(' dash',i+1)
        if re.search(r'[\u0CE6-\u0CEF]',k): print(' kannada digit',i+1)
        if kd=='ID': tot+=1
        if kd=='blank': opts={}
    cnt=lambda L,p: sum(1 for l in L if l.startswith(p))
    for p in ('=== ','ANS: ','E: ','S: ','T: ','(A) ','(B) ','(C) ','(D) '):
        if cnt(src,p)!=cnt(kn,p): print(' count diff',p,cnt(src,p),cnt(kn,p))
print('entries',tot)


