import json,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for l in io.open('raw/cseX.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['ref'] in ('23','167','187','302','159','247','353','267','430','433','51','160','1','2'): print(json.dumps({k:r[k] for k in ('ref','page','tags','stem','opts','ans')},ensure_ascii=False)); print('   EXPL:',r['expl'][:150]) 
