import json,glob,os,sys
base=os.path.dirname(os.path.abspath(__file__))
parts=sorted(glob.glob(os.path.join(base,'brk02parts','*.txt')))
out=os.path.join(base,'raw','brk_02.jsonl')
recs=[];ch=None;pg=None;cur=None
def flush():
    global cur
    if cur: recs.append(cur)
    cur=None
for f in parts:
    for line in open(f,encoding='utf-8'):
        line=line.rstrip('\n').strip()
        if not line: continue
        if line.startswith('#CH '): flush(); ch=line[4:].strip(); continue
        if line.startswith('#P '): flush(); pg=int(line[3:]); continue
        if line.startswith('Q '):
            flush(); n,tags,ans=line[2:].split('|')
            cur={"src":"brk","ref":f"{ch}-{n.strip()}","page":pg,"tags":tags.strip(),"lang":"kn","stem":"","opts":[],"ans":ans.strip(),"expl":""}
            continue
        if line.startswith('- '): cur['opts'].append(line[2:].strip()); continue
        cur['stem']=(cur['stem']+'\n'+line) if cur['stem'] else line
flush()
with open(out,'w',encoding='utf-8') as o:
    for r in recs: o.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),'records;',sum(r['ans']=='?' for r in recs),'?')
sys.stdout.reconfigure(encoding='utf-8')
from collections import defaultdict
nums=defaultdict(list)
for r in recs:
    ch,n=r['ref'].rsplit('-',1); nums[ch].append(int(n))
    if len(r['opts'])!=4 or not r['stem'] or r['ans'] not in 'abcd?': print('CHECK',r['ref'],r['page'],len(r['opts']),r['ans'])
for ch,ns in nums.items():
    exp=list(range(ns[0],ns[-1]+1))
    print(ch,ns[0],ns[-1],len(ns),'gaps/dups:',sorted(set(exp)-set(ns)),[x for x in ns if ns.count(x)>1])
