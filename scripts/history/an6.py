import re,io,sys,json; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for l in io.open('raw/cseX.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['ref'] in ('267','422','425','140'): print(r['ref'],r['page'],r['stem'][:2200],r['opts'],r['ans'],'\n')
