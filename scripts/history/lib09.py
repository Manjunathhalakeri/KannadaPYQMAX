import json, re
OUT = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_09.jsonl"
M = {'ಎ':'a','ಬಿ':'b','ಸಿ':'c','ಡಿ':'d','a':'a','b':'b','c':'c','d':'d','?':'?'}
def cl(s):
    s = re.sub('[\u200b\u200c\u200d]', '', s)
    return '\n'.join(re.sub(r'[ \t]+', ' ', x).strip() for x in s.split('\n')).strip()
def key(s):
    d = {}
    for n, l in re.findall(r'(\d+)\)\s*([ಎಬಸಡ]ಿ?|[abcd?])', s):
        d[int(n)] = M[l]
    return d
def add(page, title, k, qs):
    kd = key(k) if isinstance(k, str) else k
    with open(OUT, 'a', encoding='utf-8') as f:
        for q in qs:
            n, tags, stem, opts = q[:4]
            ans = q[4] if len(q) > 4 else kd.get(n, '?')
            rec = {"src": "brk", "ref": cl(title) + '-' + str(n), "page": page, "tags": cl(tags), "lang": "kn",
                   "stem": cl(stem), "opts": [cl(o) for o in opts], "ans": ans, "expl": ""}
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(page, len(qs), [ (q[0], q[4] if len(q)>4 else kd.get(q[0],'?')) for q in qs])
