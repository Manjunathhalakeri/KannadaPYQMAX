import sys,glob
SP=sys.argv[1]
for stem in ['46_a','46_b','46_c','46_d']:
    def ents(L):
        out=[];cur=None
        for l in L:
            if l.startswith('=== '): cur=[l];out.append(cur)
            elif cur is not None and l.strip(): cur.append(l)
        return out
    s=ents(open(f'{SP}/m07/src_{stem}.txt',encoding='utf-8').read().split('\n'))
    k=[]
    for f in sorted(glob.glob(f'{SP}/k07/src_{stem}_*.txt')): k+=open(f,encoding='utf-8').read().split('\n')
    k=ents(k)
    for a,b in zip(s,k):
        ca=sum(l.count('**') for l in a); cb=sum(l.count('**') for l in b)
        if ca!=cb: print(stem,a[0][:10],ca,cb)
