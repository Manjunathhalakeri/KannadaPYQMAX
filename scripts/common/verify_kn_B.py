import re,glob,sys
SP=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
src=open(SP+r'\m02\src_B.txt',encoding='utf-8').read().split('\n')
kn=[]
for f in sorted(glob.glob(SP+r'\k02\src_B_*.txt')):
    kn+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
def entries(lines):
    out=[];cur=None
    for l in lines:
        if l.startswith('=== '):
            cur=[l];out.append(cur)
        elif cur is not None: cur.append(l)
    return out
S=entries(src);K=entries(kn)
print(len(S),len(K))
bad=0
for s,k in zip(S,K):
    if s[0]!=k[0]: print('HDR',s[0],k[0]);bad+=1
    def cnt(e,p): return sum(1 for l in e if l.startswith(p))
    for p in ['(A) ','(B) ','(C) ','(D) ','ANS: ','E: ','T: ','S: ']:
        if cnt(s,p)!=cnt(k,p): print('CNT',s[0][:12],p,cnt(s,p),cnt(k,p));bad+=1
    # nonblank line count
    ns=len([l for l in s if l.strip()]);nk=len([l for l in k if l.strip()])
    if ns!=nk: print('LINES',s[0][:12],ns,nk);bad+=1
    opts={l[:3]:l[4:] for l in k if re.match(r'\([A-D]\) ',l)}
    for l in k:
        if l.startswith('ANS: '):
            m=re.match(r'ANS: \(([A-D])\) (.*)',l)
            if opts.get(f'({m.group(1)})')!=m.group(2): print('ANS',k[0][:12]);bad+=1
            sm=[x for x in s if x.startswith('ANS: ')][0][5:8]
            if sm!=l[5:8]: print('ANSLETTER',k[0][:12]);bad+=1
    # T labels
    st=[l for l in s if l.startswith('T: ')];kt=[l for l in k if l.startswith('T: ')]
    if st and kt:
        a=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )',st[0]);b=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )',kt[0])
        if a!=b: print('TLAB',s[0][:12]);bad+=1
    # Q refs
    if re.findall(r'Q\{\{\w+\}\}',' '.join(s))!=re.findall(r'Q\{\{\w+\}\}',' '.join(k)): print('QREF',s[0][:12]);bad+=1
    # bold count
    bs=' '.join(s).count('**');bk=' '.join(k).count('**')
    if bs!=bk: print('BOLD',s[0][:12],bs,bk)
    # capital letter brackets outside options/ANS
    for l in k:
        if not re.match(r'(\([A-D]\) |ANS: \([A-D]\) )',l) and re.search(r'\([A-D]\)',l): print('CAPBR',k[0][:12],l[:40]);bad+=1
    for l in k:
        if '—' in l or '\ufffd' in l: print('EMDASH',k[0][:12])
        if re.search(r'[\u0D80-\u0DFF]',l): print('SINHALA',k[0][:12])
print('bad',bad)
