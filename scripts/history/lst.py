import json,sys
sys.stdout.reconfigure(encoding='utf-8')
for l in open('raw/cseM.jsonl',encoding='utf8'):
    r=json.loads(l)
    print(r['ref'],r['page'],r['tags'],r['ans'],'|',r['stem'].replace('\n',' // ')[:230],'||',' ## '.join(o[:40] for o in r['opts']))
