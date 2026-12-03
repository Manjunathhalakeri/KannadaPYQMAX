import json,re,random,collections
R=[json.loads(l) for l in open(r'C:\Users\SCL\Downloads\..\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\chap.jsonl',encoding='utf8')]
print('notag',sum(not r['tags'] for r in R))
c=collections.Counter(r['tags'] for r in R if r['tags'] and not re.search(r'(19|20)\d\d',r['tags']))
print(c.most_common(30))
print(collections.Counter(r['tags'].count(';') for r in R))
print([r['tags'] for r in R if ';' in r['tags']][:10])
# stems with stray lone numbers
for r in R:
    if re.search(r'\n\d{1,3}$',r['stem']) or re.search(r'^\d',r['stem']) : print('stemnum',r['ref'],r['stem'][:80])
random.seed(7)
for r in random.sample(R,14):
    print('---',r['ref'],'p',r['page'],r['tags'],'ans',r['ans']); print(r['stem']); print(r['opts'])
