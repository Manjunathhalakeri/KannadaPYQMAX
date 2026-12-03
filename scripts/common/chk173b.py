import sys,glob,re
sp=sys.argv[1]
def rd(p): return open(p,encoding='utf-8').read().split('\n')
src=rd(sp+r'\parts17a\src_173_b.txt')
out=[]
for f in sorted(glob.glob(sp+r'\parts17k\src_173_b_0*.txt')): out+=rd(f)
for n,L in (('src',src),('out',out)):
    print(n,sum(l.startswith('=== ') for l in L),sum(l.startswith('ANS: ') for l in L),[sum(1 for l in L if re.match(r'\([A-D]\) ',l))],sum(l[:3]=='E: ' for l in L),sum(l[:3]=='T: ' for l in L),sum(l[:3]=='I: ' for l in L),sum(l[:3]=='S: ' for l in L),sum(l.count('**') for l in L),sum(l.count('!!') for l in L))
# ans match
for i,l in enumerate(out):
    if l.startswith('ANS: '):
        m=re.match(r'ANS: \((.)\) (.*)',l)
        opts=[x for x in out[i-4:i]]
        o=[x for x in opts if x.startswith('('+m.group(1)+') ')]
        if not o or o[0][4:]!=m.group(2): print('MISMATCH',l)
print(any('—' in l for l in out))
