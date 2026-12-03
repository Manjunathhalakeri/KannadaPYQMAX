import sys,json,glob,collections
sys.stdout.reconfigure(encoding='utf-8')
d=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\w06'
ch=collections.defaultdict(list); recs=[]
for f in sorted(glob.glob(d+r'\p*.jsonl')):
    for l in open(f,encoding='utf-8'):
        if l.strip(): r=json.loads(l); recs.append(r)
for r in recs:
    c,n=r['ref'].rsplit('-',1); ch[c].append(int(n))
for c,ns in ch.items():
    miss=sorted(set(range(min(ns),max(ns)+1))-set(ns))
    print(c[:40],min(ns),max(ns),len(ns),'missing',miss)
print([ (r['ref'][-3:],r['ans']) for r in recs if r['page']==180])
for r in recs:
    if r['ans']=='?': print('Q',r['ref'],r['page'])
print(json.dumps(recs[-1],ensure_ascii=False))
print(len(recs))
