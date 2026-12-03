import re,glob,sys
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
src=open(SP+'/m03/src_01.txt',encoding='utf-8').read().split('\n')
kn=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(SP+'/k03/src_01_*.txt'))).split('\n')
while kn and kn[-1]=='': kn.pop()
while src and src[-1]=='': src.pop()
print(len(src),len(kn))
def ents(L):
    d=[];cur=None
    for l in L:
        if l.startswith('=== '):
            cur=[l];d.append(cur)
        elif cur is not None: cur.append(l)
    return d
S=ents(src);K=ents(kn)
print(len(S),len(K))
errs=0
def e(*a):
    global errs;errs+=1;print(*a)
P=r'^(\([A-D]\) |ANS: |E: |T: |S: )'
for s,k in zip(S,K):
    id=s[0]
    if s[0]!=k[0]: e('hdr',s[0],k[0])
    if len(s)!=len(k): e('len',id,len(s),len(k))
    for a,b in zip(s,k):
        pa=re.match(P,a); pb=re.match(P,b)
        if (pa.group(1) if pa else None)!=(pb.group(1) if pb else None): e('prefix',id,a[:20],b[:20])
        if a.count('**')!=b.count('**'): e('bold',id,a.count('**'),b.count('**'),b[:40])
        if a.count('!!')!=b.count('!!'): e('!!',id)
        if sorted(re.findall(r'Q\{\{\w+\}\}',a))!=sorted(re.findall(r'Q\{\{\w+\}\}',b)): e('Qref',id)
        if a.startswith('T: '):
            if re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a)!=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b): e('tlabels',id)
            if a.count(' || ')!=b.count(' || '): e('sep',id)
    opts={}
    for l in k:
        m=re.match(r'^\(([A-D])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r'^ANS: \(([A-D])\) (.*)$',l)
        if m and opts.get(m.group(1))!=m.group(2): e('ANSmismatch',id)
    for l in k[1:]:
        body=l
        if re.match(r'^\([A-D]\) ',l): body=l[4:]
        if l.startswith('ANS: '): body=l[9:]
        body=body.replace('ಪ್ರತಿಪಾದನೆ (A):','').replace('Assertion (A):','')
        if re.search(r'\([A-D]\)',body): e('stray',id,l[:50])
        if '\u2014' in l or '\u2013' in l: e('dash',id)
        if re.search(r'[\u0CE6-\u0CEF]',l): e('kndigit',id)
print('errors',errs)
