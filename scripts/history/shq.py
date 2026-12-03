import sys,json
sys.path.insert(0,r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist')
import parse_y33m as p
# usage: shq.py page ref
pg=int(sys.argv[1]); ref=sys.argv[2]
recs,log=p.main(max(9,pg-1),pg+1)
for r in recs:
    if r['ref']==ref and r['page']==pg:
        for l in r['lines']:
            print(round(l['x0']),round(l['y0']),'T' if l['term'] else ' ','B' if l['bold'] else ' ',repr(l['eng'][:100]),'|',repr(l['full'][:60]))
        s,o,t=p.build(r)
        print(json.dumps(dict(stem=s,opts=o,tags=t,ans=r['ans']),ensure_ascii=False))
