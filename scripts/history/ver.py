import json,collections,re
R=[json.loads(l) for l in open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\chap.jsonl',encoding='utf8')]
print(len(R), 'ans?',sum(r['ans']=='?' for r in R))
d=collections.defaultdict(list)
for r in R:
    c,n=map(int,r['ref'].split('.')); d[c].append(n)
for c,v in d.items():
    miss=[x for x in range(1,max(v)+1) if x not in v]
    if miss: print('gap ch',c,miss)
print('opts!=4:',collections.Counter(len(r['opts']) for r in R))
for r in R:
    if len(r['opts'])!=4: print(r['ref'],r['page'],len(r['opts']),r['stem'][:60].replace('\n','/'))
print('nostem',[r['ref'] for r in R if not r['stem']])
print('ans?',[r['ref'] for r in R if r['ans']=='?'][:60])
print('FFFD',sum('\ufffd' in json.dumps(r,ensure_ascii=False) for r in R))
