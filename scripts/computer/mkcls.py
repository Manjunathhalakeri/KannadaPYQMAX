import json, io, re, os
# usage: mkcls.py -> pre_map.json (page / topic based) and cls/in_NN.txt for everything else
os.chdir(os.path.dirname(os.path.abspath(__file__)))
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = set(g for v in auto.values() for g in v[1:])
recs = [json.loads(l) for l in io.open('unified.jsonl', encoding='utf-8')]
RANGES = [(9, 35, 'C01'), (36, 53, 'C02'), (54, 78, 'C03'), (79, 111, 'C04'), (112, 150, 'C05'), (151, 205, 'C06'), (206, 231, 'C07'),
          (232, 277, 'C08'), (278, 358, 'C09'), (359, 389, 'C10'), (390, 445, 'C11'), (446, 501, 'C12'), (502, 534, 'C13'),
          (535, 554, 'C14'), (555, 565, 'C15'), (566, 572, 'C14'), (573, 592, 'C15')]
SELMAP = {'SEL06': 'C11', 'SEL07': 'C12', 'SEL08': 'C13'}
pre = {}; need = []
for r in recs:
    if r['bad'] or r['gid'] in removed: continue
    if r['src'] == 'comp':
        for a, b, c in RANGES:
            if a <= r['page'] <= b: pre[r['gid']] = c; break
        else: need.append(r)
    elif r['src'] == 'sel' and r['subj'] in SELMAP: pre[r['gid']] = SELMAP[r['subj']]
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
