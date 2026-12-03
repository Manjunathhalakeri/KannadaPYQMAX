import json, sys
OUT = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_09.jsonl'
src = sys.argv[1]
have = set(json.loads(l)['ref'] for l in open(OUT, encoding='utf-8') if l.strip())
new = [json.loads(l) for l in open(src, encoding='utf-8') if l.strip()]
n = 0
with open(OUT, 'a', encoding='utf-8') as f:
    for r in new:
        full = {"src": "brk", "ref": r['ref'], "page": r['page'], "tags": r.get('tags', ''), "lang": "kn",
                "stem": r['stem'], "opts": r['opts'], "ans": r['ans'], "expl": ""}
        assert full['ans'] in 'abcde?' and len(full['ans']) == 1, r
        if full['ref'] in have:
            print('DUP', full['ref']); continue
        have.add(full['ref'])
        f.write(json.dumps(full, ensure_ascii=False) + '\n'); n += 1
print('appended', n, 'total', len(have))
