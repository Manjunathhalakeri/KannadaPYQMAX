import sys,json,glob,collections
sys.stdout.reconfigure(encoding='utf-8')
d=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
recs=[]
for f in sorted(glob.glob(d+r'\parts08\p2*.jsonl')):
    for l in open(f,encoding='utf-8'):
        if l.strip(): recs.append(json.loads(l))
c=collections.Counter(r['ref'] for r in recs)
print('dups',[k for k,v in c.items() if v>1])
bad=[r['ref'] for r in recs if not r['stem'] or len(r['opts'])<3 or r['ans'] not in 'abcde?']
print('bad',bad)
with open(d+r'\raw\brk_08.jsonl','w',encoding='utf-8') as o:
    for r in recs: o.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),sum(r['ans']=='?' for r in recs))
for r in recs:
    if r['ans']=='?': print(r['ref'],r['page'])
