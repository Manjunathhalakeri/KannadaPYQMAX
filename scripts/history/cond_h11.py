import sys,re
src,out=sys.argv[1],sys.argv[2]
L=open(src,encoding='utf-8').read().split('\n')
o=[];sec='';i=0;n=0
cur=None
for ln in L:
    if ln.startswith('### '):
        o.append('\n'+ln[:12]);continue
    if ln.startswith('=== '):
        cur={'g':ln[4:].split('|')[0].strip(),'stem':None};n+=1;continue
    if cur is None: continue
    if cur['stem'] is None and ln.strip():
        cur['stem']=ln.strip();continue
    if ln.startswith('ANS:'):
        cur['ans']=ln[4:].strip()
    if ln.startswith('E:'):
        e=re.sub(r'\*\*','',ln[2:].strip())
        o.append(f"{cur['g']}: {cur['stem'][:110]} => {cur.get('ans','')[:70]} || {e[:220]}")
        cur=None
open(out,'w',encoding='utf-8').write('\n'.join(o))
print(n,len(o))
