import sys;sys.stdout.reconfigure(encoding='utf-8')
import json,glob,os
d=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
print(os.path.exists(d+r'\raw\brk_08.jsonl'))
for f in sorted(glob.glob(d+r'\parts08\*.jsonl')):
    rs=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
    print(os.path.basename(f),len(rs),[r['ref'] for r in rs][:1],[r['ref'] for r in rs][-1:],sum(r['ans']=='?' for r in rs), set(r['page'] for r in rs))
print(json.dumps(rs[-1],ensure_ascii=False))

