import json, sys
out = sys.argv[1]; srcs = sys.argv[2:]
recs = []
for src in srcs:
    page = None; pref = None
    for line in open(src, encoding='utf-8-sig'):
        line = line.rstrip('\n')
        if not line.strip(): continue
        if line.startswith('#C '): pref = line[3:].strip(); continue
        if line.startswith('#P '): page = int(line[3:]); continue
        f = [x.strip() for x in line.split('~')]
        num, tags, stem = f[0], f[1], f[2]; opts = f[3:-1]; ans = f[-1]
        assert ans in 'abcde?' and len(ans) == 1, line
        assert 2 <= len(opts) <= 5, line
        assert ans == '?' or 'abcde'.index(ans) < len(opts), line
        recs.append(dict(src='brk', ref=f'{pref}-{num}', page=page, tags=tags, lang='kn',
                         stem=stem.replace('\\n', '\n'), opts=[o.replace('\\n', '\n') for o in opts], ans=ans, expl=''))
refs = [r['ref'] for r in recs]
dups = {x for x in refs if refs.count(x) > 1}
with open(out, 'w', encoding='utf-8') as fo:
    for r in recs: fo.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(recs), 'q:', sum(r['ans'] == '?' for r in recs), 'dupref:', dups)
