import json,sys,collections
f=sys.argv[1]
log=json.load(open(f+'.log'))
print([x for x in log if x[0]!='skipcand'][:80])
print([x for x in log if x[0]=='skipcand'][:80])
r=[json.loads(l) for l in open(f,encoding='utf8')]
seq=[];s=None
for x in r:
    n=int(x['ref'])
    if s and n==s[1]+1: s[1]=n;s[3]=x['page']
    else:
        s=[n,n,x['page'],x['page']];seq.append(s)
print(seq)
print('ans?',sum(1 for x in r if x['ans']=='?'))
print('opts count',collections.Counter(len(x['opts']) for x in r))
print('no tags',sum(1 for x in r if not x['tags']))
