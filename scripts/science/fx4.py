import re,io,glob,json,collections
lab={}; bad=[]
for rv in sorted(glob.glob('fx/rv_*.txt')):
    n=rv[-7:-4]
    ids=re.findall(r'^### (\w+) ',io.open(rv,encoding='utf-8').read(),re.M)
    rows=[[y.strip() for y in l.split('|')] for l in io.open('fx/lab_%s.txt'%n,encoding='utf-8-sig').read().splitlines() if l.strip()]
    if [r[0] for r in rows]!=ids: bad.append(n)
    for r in rows:
        assert r[1] in ('CALC','KEEP','BORDER'),(n,r)
        lab[r[0]]=(r[1], r[2] if len(r)>2 else '')
print('bad batches',bad,'labelled',len(lab))
c=collections.Counter(v[0] for v in lab.values()); print(c)
d=json.load(open('fx_cand.json')); wide=d['wide']; book=d['book']
assert set(lab)==set(wide), (len(set(wide)-set(lab)),len(set(lab)-set(wide)))
json.dump(lab,open('fx/labels.json','w'))
per=collections.defaultdict(collections.Counter)
for i,(l,_) in lab.items(): per[wide[i]][l]+=1
for ch in sorted(per): print(ch,dict(per[ch]),'of',len(book[ch]))
