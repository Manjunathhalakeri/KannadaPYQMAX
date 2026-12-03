import json,sys
sys.stdout.reconfigure(encoding='utf-8')
for l in open('raw/cseM.jsonl',encoding='utf8'):
    r=json.loads(l)
    if '\n' in r['stem'] or any(len(o)<2 for o in r['opts']):
        print('##',r['ref'],r['page'],r['ans']); print(r['stem']); print(' | '.join(r['opts']))
