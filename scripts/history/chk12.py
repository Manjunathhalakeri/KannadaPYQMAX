import json,collections,sys,subprocess
h=sys.argv[1]
recs=[json.loads(l) for l in open(h+r'\raw\brk_12.jsonl',encoding='utf-8')]
print(len(recs))
c=collections.OrderedDict()
for r in recs: c.setdefault(r['page'],[]).append(r['ref'])
for p,v in c.items(): print(p,len(v),v[0],v[-1])
print(len(set(r['ref'] for r in recs)))
