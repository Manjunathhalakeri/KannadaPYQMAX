import json,io,sys,re,random; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
R=[json.loads(l) for l in io.open('raw/cseX.jsonl',encoding='utf-8')]
print('bracket in stem:',[(r['ref'],re.findall(r'\[[^\]]*\]',r['stem'])) for r in R if re.search(r'\[[^\]]*\]',r['stem'])])
print('Ans/Refer in expl:',[r['ref'] for r in R if re.search(r'Refer|refer Q',r['expl'])])
print('empty expl',sum(1 for r in R if not r['expl']),'max expl',max(len(r['expl']) for r in R))
print('stem start lower/odd',[(r['ref'],r['stem'][:40]) for r in R if re.match(r'^[a-z\d]',r['stem'])])
print('non-ascii junk',[(r['ref'],sorted(set(c for c in r['stem']+''.join(r['opts']) if ord(c)>127))) for r in R if any(ord(c)>127 for c in r['stem']+''.join(r['opts']))])
for r in R:
    if r['ref'] in ('3','13','24','125','167','259'): print(json.dumps(r,ensure_ascii=False)[:700])
