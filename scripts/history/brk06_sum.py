import sys;sys.stdout.reconfigure(encoding='utf-8')
import json,glob,os,collections
d=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\w06'
allrefs=collections.Counter()
for f in sorted(glob.glob(d+r'\p*.jsonl')):
    rs=[]
    for i,l in enumerate(open(f,encoding='utf-8')):
        l=l.strip()
        if not l: continue
        try: rs.append(json.loads(l))
        except Exception as e: print('BAD',f,i,e)
    for r in rs: allrefs[r['ref']]+=1
    pages=set(r['page'] for r in rs)
    q=sum(r['ans']=='?' for r in rs)
    bad=[r['ref'] for r in rs if len(r['opts'])!=4 or not r['stem']]
    print(os.path.basename(f),len(rs),pages,'?=',q,'bad',bad, rs[0]['ref'] if rs else '', '..', rs[-1]['ref'] if rs else '')
print('dups',[k for k,v in allrefs.items() if v>1])

