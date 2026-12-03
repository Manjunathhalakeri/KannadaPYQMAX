import json, io, re, os
# usage: mkcls.py -> pre_map.json (rly clear sub-subjects) and cls/in_NN.txt for everything else
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = {}
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = set(g for v in auto.values() for g in v[1:])
recs = [json.loads(l) for l in io.open('unified.jsonl', encoding='utf-8')]
pre = {}; need = []
for r in recs:
    if r['bad'] or r['gid'] in removed: continue
    if r['src'] == 'rly':
        sub = r['subj'].split(' - ', 1)[1]
        for k, v in M.items():
            if sub.startswith(k): pre[r['gid']] = v; break
        else: need.append(r)
    else: need.append(r)
json.dump(pre, open('pre_map.json', 'w'))
os.makedirs('cls', exist_ok=True)
per = 220; n = 0
for i in range(0, len(need), per):
    n += 1
    with io.open('cls/in_%02d.txt' % n, 'w', encoding='utf-8') as f:
        for r in need[i:i + per]:
            o = ' '.join('(%s) %s' % ('abcde'[j], t[:28]) for j, t in enumerate(r['opts'][:5]))
            f.write('%s | %s | %s\n' % (r['gid'], re.sub(r'\s+', ' ', r['stem'])[:170], o[:120]))
print('premapped', len(pre), 'to classify', len(need), 'files', n)
