import sys,re,glob
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
def ents(p):
    out={};cur=None
    for l in open(p,encoding='utf-8').read().split('\n'):
        if l.startswith('=== '): cur=l.split(' ')[1];out[cur]=[]
        elif cur: out[cur].append(l)
    return out
for stem in ['206_a','206_b']:
    s=ents(f'{SP}/m20/src_{stem}.txt')
    k={}
    for f in sorted(glob.glob(f'{SP}/k20/src_{stem}_[0-9][0-9].txt')): k.update(ents(f))
    for i in s:
        for a,b in zip(s[i],k[i]):
            if a.count('**')!=b.count('**'): print(i,a.count('**'),b.count('**'));print(a);print(b)
