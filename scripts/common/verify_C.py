import sys,re,glob
sp=sys.argv[1]
src=open(sp+r'\m02\src_C.txt',encoding='utf8').read().split('\n')
kn=[]
for f in sorted(glob.glob(sp+r'\k02\src_C_*.txt')):
    kn+=open(f,encoding='utf8').read().split('\n')
def cnt(L):
    return dict(ent=sum(l.startswith('=== ') for l in L),ans=sum(l.startswith('ANS: ') for l in L),opt=sum(bool(re.match(r'\([A-D]\) ',l)) for l in L),E=sum(l.startswith('E: ') for l in L),T=sum(l.startswith('T: ') for l in L),S=sum(l.startswith('S: ') for l in L),H=sum(l.startswith('#') for l in L),blank=sum(l=='' for l in L))
print(cnt(src));print(cnt(kn))
# ids
si=[l for l in src if l.startswith('=== ')]; ki=[l for l in kn if l.startswith('=== ')]
print(si==ki)
# ANS vs option
opts={}
bad=0
for i,l in enumerate(kn):
    m=re.match(r'\(([A-D])\) (.*)',l)
    if m: opts[m.group(1)]=m.group(2)
    if l.startswith('=== '): opts={}
    m=re.match(r'ANS: \(([A-D])\) (.*)',l)
    if m and opts.get(m.group(1))!=m.group(2): bad+=1;print('ANSBAD',kn[i][:60])
print('bad',bad)
# T labels
for a,b in zip([l for l in src if l.startswith('T: ')],[l for l in kn if l.startswith('T: ')]):
    la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',a); lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',b)
    if la!=lb or a.count(' || ')!=b.count(' || '): print('TBAD',b[:50])
# bold counts per line & Q refs
sb=[l for l in src if l]; kb=[l for l in kn if l]
for a,b in zip(sb,kb):
    if a.count('**')!=b.count('**'): print('BOLD',a[:40],a.count('**'),b.count('**'))
    if re.findall(r'Q\{\{\w+\}\}',a)!=re.findall(r'Q\{\{\w+\}\}',b): print('QREF',a[:40])
txt='\n'.join(kn)
print(len(re.findall(r'\((?:[A-D])\)',txt)), '— (X) occurrences total; src', len(re.findall(r'\((?:[A-D])\)','\n'.join(src))))
print('emdash','—' in txt, re.findall(r'\([A-D]\)',' '.join(l for l in kn if not re.match(r'(\([A-D]\) |ANS)',l))))
