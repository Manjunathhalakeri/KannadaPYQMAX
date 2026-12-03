import json,re,random
R=[json.loads(l) for l in open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\chap.jsonl',encoding='utf8')]
for r in R:
    txt=r['stem']+' '+' | '.join(r['opts'])
    flags=[]
    if re.search(r'[A-Z]{4,} [A-Z]{3,}',txt) : flags.append('caps')
    if any(re.search(r'(^|\s)%d$'%r['page'],o) for o in r['opts']): flags.append('pgno')
    if re.search(r'\[|\]',txt): flags.append('brk')
    if any(len(o)>200 for o in r['opts']): flags.append('longopt')
    if len(r['stem'])>900: flags.append('longstem')
    if any(o=='' for o in r['opts']): flags.append('emptyopt')
    if re.search(r'\bYCT\b|Pinnacle|t\.me|Telegram',txt): flags.append('pub')
    if flags: print(r['ref'],r['page'],flags, (txt[:150]).replace('\n','/'))
