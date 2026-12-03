import sys,re
src,out=sys.argv[1],sys.argv[2]
L=open(src,encoding='utf-8').read().split('\n')
o=[];cur=None
def eng(s):
    toks=re.findall(r'\(([^()]*[A-Za-z0-9][^()]*)\)|(\d{2,4})',s)
    r=[]
    for a,b in toks:
        t=a or b
        if t not in r: r.append(t)
    return ', '.join(r)
for ln in L:
    if ln.startswith('### '):
        o.append('\n'+ln[:10]);continue
    if ln.startswith('=== '):
        cur={'g':ln[4:].split('|')[0].strip(),'stem':None};continue
    if cur is None: continue
    if cur['stem'] is None and ln.strip():
        cur['stem']=ln.strip();continue
    if ln.startswith('ANS:'):
        cur['ans']=ln[4:].strip()
    if ln.startswith('E:'):
        o.append(f"{cur['g']}: {eng(cur['stem'])} => {eng(cur.get('ans',''))} || {eng(ln)[:300]}")
        cur=None
open(out,'w',encoding='utf-8').write('\n'.join(o))
