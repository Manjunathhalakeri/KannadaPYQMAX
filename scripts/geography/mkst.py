import json, io, glob, re, os, sys
# usage: mkst.py Gxx -> st/in_Gxx.txt (questions left after repeat removal, short form) and dedup_Gxx.json (REMOVE/SEE decisions)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1]
m = json.load(io.open('cls_map.json', encoding='utf-8'))
recs = {}
for ln in io.open('unified.jsonl', encoding='utf-8'):
    r = json.loads(ln); recs[r['gid']] = r
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = {}; see = {}
for k, v in auto.items():
    for g in v[1:]: removed[g] = v[0]
for f in sorted(glob.glob('dedup/dd_%s_*.txt' % ch)):
    for l in io.open(f, encoding='utf-8-sig'):
        p = [x.strip() for x in l.strip().split('|')]
        if len(p) >= 3 and p[0] == 'REMOVE' and re.fullmatch(r'G\d{5}', p[1]): removed[p[1]] = p[2]
        if len(p) >= 3 and p[0] == 'SEE' and re.fullmatch(r'G\d{5}', p[1]): see[p[1]] = p[2]
def root(g):
    while g in removed: g = removed[g]
    return g
keep = [g for g, c in m.items() if c == ch and g not in removed and not recs[g]['bad']]
# merge tags of removed into their root
tags = {}
for g, t in removed.items():
    rg = root(g)
    if recs[g]['tags']: tags.setdefault(rg, []).append(recs[g]['tags'])
json.dump({'keep': keep, 'see': {k: v for k, v in see.items() if k in keep}, 'tags': tags}, io.open('dedup_%s.json' % ch, 'w', encoding='utf-8'), ensure_ascii=False)
os.makedirs('st', exist_ok=True)
with io.open('st/in_%s.txt' % ch, 'w', encoding='utf-8') as f:
    for g in keep:
        r = recs[g]
        o = ' '.join('(%s) %s' % ('abcde'[i], t[:35]) for i, t in enumerate(r['opts'][:5]))
        f.write('%s | en | %s | %s\n' % (g, re.sub(r'\s+', ' ', r['stem'])[:200], o[:150]))
print(ch, 'keep', len(keep), 'removed in chapter', sum(1 for g in removed if m.get(g) == ch), 'see', len(dedup_see := [k for k in see if k in keep]))
