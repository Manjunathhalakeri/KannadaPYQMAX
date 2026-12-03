import json, io, re, os
# usage: mkcls.py -> cls/in_NN.txt (all non-bad, non auto-duplicate questions, ~210 per file)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = set(g for v in auto.values() for g in v[1:])
recs = [json.loads(l) for l in io.open('unified.jsonl', encoding='utf-8')]
keep = [r for r in recs if not r['bad'] and r['gid'] not in removed]
os.makedirs('cls', exist_ok=True)
per = 210; n = 0
for i in range(0, len(keep), per):
    n += 1
    with io.open('cls/in_%02d.txt' % n, 'w', encoding='utf-8') as f:
        for r in keep[i:i + per]:
            o = ' '.join('(%s) %s' % ('abcde'[j], t[:30]) for j, t in enumerate(r['opts'][:5]))
            f.write('%s | %s | %s\n' % (r['gid'], re.sub(r'\s+', ' ', r['stem'])[:170], o[:130]))
print('questions', len(keep), 'files', n)
