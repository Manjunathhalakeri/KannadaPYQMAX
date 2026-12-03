import re,glob,sys
sp=sys.argv[1]
src=open(sp+r'\parts17a\src_172_b.txt',encoding='utf-8').read().split('\n')
out=[]
for f in sorted(glob.glob(sp+r'\parts17k\src_172_b_*.txt')):
    out+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
def cnt(l,p): return sum(1 for x in l if x.startswith(p))
for p in ['=== ','ANS: ','E: ','T: ','I: ','S: ','(A) ','(B) ','(C) ','(D) ']:
    print(p,cnt(src,p),cnt(out,p))
hs=[x for x in src if x.startswith('===')]; ho=[x for x in out if x.startswith('===')]
print(hs==ho)
# ANS equals option
for i,l in enumerate(out):
    if l.startswith('ANS: '):
        m=re.match(r'ANS: \((.)\) (.*)',l)
        opt=[x for x in out[i-4:i] if x.startswith('(%s) '%m.group(1))]
        if not opt or opt[0][4:]!=m.group(2): print('ANS mismatch',i,l)
print(len(re.findall(r'\*\*',''.join(src))),len(re.findall(r'\*\*',''.join(out))),''.join(src).count('!!'),''.join(out).count('!!'))
print(any('—' in x for x in out))
