import json, io, re, os, sys
# usage: mkau.py Gxx  -> au/in_Gxx_NN.txt (about 22 entries each, in sub-topic order) + au/topics_Gxx.json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1]
D = json.load(io.open('dedup_%s.json' % ch, encoding='utf-8'))
recs = {}
for ln in io.open('unified.jsonl', encoding='utf-8'):
    r = json.loads(ln); recs[r['gid']] = r
topics = {}; sub = {}; removed = {}; moved = {}; see = dict(D['see'])
for l in io.open('st/out_%s.txt' % ch, encoding='utf-8-sig'):
    p = [x.strip() for x in l.strip().split('|')]
    if p[0] == 'TOPIC' and len(p) >= 4: topics[int(p[1])] = (p[2], p[3])
    elif p[0] == 'SUB' and len(p) >= 3: sub[p[1]] = int(p[2])
    elif p[0] == 'REMOVE' and len(p) >= 3: removed[p[1]] = p[2]
    elif p[0] == 'SEE' and len(p) >= 3: see[p[1]] = p[2]
    elif p[0] == 'MOVE' and len(p) >= 3: moved[p[1]] = p[2]
keep = [g for g in D['keep'] if g not in removed and g not in moved]
for g in keep:
    if g not in sub: sub[g] = max(topics) if topics else 1
for g in list(see):
    if g not in keep or see[g] not in keep: see.pop(g)
order = sorted(keep, key=lambda g: (sub[g], g))
os.makedirs('au', exist_ok=True)
def entry(g):
    r = recs[g]
    def clean(t):
        out = []
        for part in [x.strip() for x in (t or '').split(';')]:
            if re.match(r'^Ans\b', part): break
            if part and len(part) < 90: out.append(part)
        return out
    tags = clean(r['tags'])
    for t in D['tags'].get(g, []): tags += clean(t)
    tg = '; '.join(dict.fromkeys(tags))[:160]
    s = '=== %s | %s | %s | %s\n' % (g, tg, r['ans'] or '?', r['orig'])
    if g in see: s += 'SEE: %s\n' % see[g]
    s += 'Q: ' + r['stem'].replace('\n', '\n   ') + '\n'
    s += '   ' + '  '.join('(%s) %s' % ('abcde'[i], t) for i, t in enumerate(r['opts'][:5])) + '\n'
    if r['expl']: s += 'SRC: ' + re.sub(r'\s+', ' ', r['expl'])[:520] + '\n'
    if r.get('chk'): s += 'CHK: ' + str(r['chk'])[:200] + '\n'
    return s + '\n'
per = 22; n = 0
for i in range(0, len(order), per):
    n += 1
    io.open('au/in_%s_%02d.txt' % (ch, n), 'w', encoding='utf-8').write(''.join(entry(g) for g in order[i:i + per]))
json.dump({'topics': topics, 'sub': sub, 'order': order, 'see': see, 'moved': moved, 'files': n}, io.open('au/topics_%s.json' % ch, 'w', encoding='utf-8'), ensure_ascii=False)
print(ch, 'entries', len(order), 'files', n, 'topics', {k: v[1] for k, v in topics.items()}, 'moved', len(moved), 'removed', len(removed))
