import json,glob,os
d=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
out=d+r'\raw\brk_06.jsonl'
assert not os.path.exists(out)
seen=set(); n=q=0
with open(out,'w',encoding='utf-8') as fo:
    for f in sorted(glob.glob(d+r'\w06\p*.jsonl')):
        for l in open(f,encoding='utf-8'):
            if not l.strip(): continue
            r=json.loads(l)
            if r['ref'] in seen: continue
            seen.add(r['ref'])
            for k in ('stem','expl'):
                r[k]=r[k].replace('\u200b','').replace('\u200c','').replace('\u200d','') if False else r[k]
            fo.write(json.dumps(r,ensure_ascii=False)+'\n'); n+=1; q+=r['ans']=='?'
print(n,q)
