import json,io,sys,re,random; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
R=[json.loads(l) for l in io.open('raw/cseX.jsonl',encoding='utf-8')]
print('suspect:')
for r in R:
    s=r['stem']
    if re.search(r'match|list|map|picture|figure|image|following (pairs|statements)|consider the following',s,re.I) and s.count('\n')<2:
        print(r['ref'],r['page'],repr(s[:160]))
print('weird chars:')
for r in R:
    t=r['stem']+' '.join(r['opts'])+r['expl']
    bad=set(c for c in t if ord(c)>0x2200 or c in '�\uf0b7\uf0a7')
    if bad: print(r['ref'],bad)
print('opts count != 4',[r['ref'] for r in R if len(r['opts'])!=4])
random.seed(7)
for r in random.sample(R,10): print(json.dumps(r,ensure_ascii=False)[:900])
