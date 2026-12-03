import sys,json,glob,collections
sys.stdout.reconfigure(encoding='utf-8')
d=sys.argv[1]
recs=[]
for f in sorted(glob.glob(d+r'\w_brk03\p0*.jsonl')):
    pr=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
    for r in pr:
        if r['page']==84 and r['ref']=='ಪಾಂಡ್ಯರು-1' and 'ಶುಂಗರ' in r['stem']: r['ref']='ಪಾಂಡ್ಯರು(16)-1'
        r['src']='brk'; r['lang']='kn'
    recs+=pr
c=collections.Counter(r['ref'] for r in recs)
print('dups',[k for k,v in c.items() if v>1])
bad=[r['ref'] for r in recs if not r['stem'] or len(r['opts'])!=4 or r['ans'] not in 'abcde?' or len(r['ans'])!=1]
print('bad',bad)
with open(d+r'\raw\brk_03.jsonl','w',encoding='utf-8') as o:
    for r in recs: o.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),sum(r['ans']=='?' for r in recs),[r['ref'] for r in recs if r['ans']=='?'])
