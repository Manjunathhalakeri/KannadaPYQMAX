import json,collections
R=[json.loads(l) for l in open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\chap.jsonl',encoding='utf8')]
d=collections.OrderedDict()
for r in R:
    c=int(r['ref'].split('.')[0]); d.setdefault(c,[]).append(r)
for c,v in d.items(): print(c,len(v),v[0]['page'],v[-1]['ref'],v[-1]['page'], v[0]['stem'][:40].replace('\n','/'))
