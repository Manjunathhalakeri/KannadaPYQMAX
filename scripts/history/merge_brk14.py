import json,glob,os
h=os.path.dirname(os.path.abspath(__file__))
out=os.path.join(h,'raw','brk_14.jsonl')
recs=[];seen=set()
if os.path.exists(out):
    for l in open(out,encoding='utf-8'):
        if l.strip():
            r=json.loads(l)
            if r['ref'] not in seen: seen.add(r['ref']);recs.append(r)
for f in sorted(glob.glob(os.path.join(h,'brk14parts','p*.jsonl'))):
    for l in open(f,encoding='utf-8'):
        if l.strip():
            r=json.loads(l)
            if r['ref'] not in seen: seen.add(r['ref']);recs.append(r)
recs.sort(key=lambda r:(r['page']))
with open(out,'w',encoding='utf-8') as fo:
    for r in recs: fo.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),'q:',sum(r['ans']=='?' for r in recs),'pages:',sorted(set(r['page'] for r in recs)))
