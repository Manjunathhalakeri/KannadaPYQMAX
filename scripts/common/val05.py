import re,sys
SP=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
src=open(SP+r'\parts3\src_05.txt',encoding='utf-8').read()
E={};cur=None
for l in src.split('\n'):
    m=re.match(r'=== (\S+) \|',l)
    if m: cur=m.group(1);E[cur]='';continue
    if cur and l.startswith('E:'): E[cur]+=l[2:].strip()+' '
    elif cur and E.get(cur) and not re.match(r'(T|I|S|ANS):',l) and l.strip() and not l.startswith('('):
        pass
def outside(text,p):
    spans=[(m.start(),m.end()) for m in re.finditer(r'\*\*.*?\*\*',text)]
    i=-1
    while True:
        i=text.find(p,i+1)
        if i<0:return False
        if not any(i<e and i+len(p)>s for s,e in spans):return True
bad=0
for l in open(SP+r'\m03\bold_05.txt',encoding='utf-8'):
    l=l.strip()
    if not l:continue
    id_,rest=l.split(' | ',1)
    for p in rest.split(' ;; '):
        n=len(p.split())
        if '**' in p or n<3 or n>14 or not outside(E[id_],p):
            print('BAD',id_,n,p);bad+=1
tips=open(SP+r'\m03\tips_05.txt',encoding='utf-8').read()
ids=set(re.findall(r'^(\S+) \|',tips,re.M))
print('missing',set(E)-ids,'bad',bad)
for l in tips.split('\n'):
    if '—' in l or re.search(r'\([A-Z]\)',l) or l.count('|')!=2 and not l.endswith('|') and l: print('FMT',l[:40])
import collections
c=collections.Counter(re.findall(r'^\S+ \| (\w) \|',tips,re.M));print(c)
