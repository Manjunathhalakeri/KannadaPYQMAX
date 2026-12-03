import json, os
OUT = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_15.jsonl'
KM = {'ಎ': 'a', 'ಬಿ': 'b', 'ಸಿ': 'c', 'ಡಿ': 'd', '?': '?'}


def add(page, chap, recs):
    """recs: list of (num, tags, stem, [opts], ans_kn)"""
    done = set()
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8'):
            if l.strip():
                r = json.loads(l)
                done.add((r['page'], r['ref']))
    n = 0
    with open(OUT, 'a', encoding='utf-8') as f:
        for num, tags, stem, opts, ans in recs:
            ref = f'{chap}-{num}'
            if (page, ref) in done:
                continue
            r = {"src": "brk", "ref": ref, "page": page, "tags": tags, "lang": "kn",
                 "stem": stem, "opts": opts, "ans": KM[ans], "expl": ""}
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
            n += 1
    print('page', page, 'added', n)
