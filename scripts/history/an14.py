import json,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for l in io.open('raw/cseX.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['ref'] in ('259','276','50','125','132','13'): print(json.dumps({k:r[k] for k in ('ref','tags','stem','opts','ans')},ensure_ascii=False))
