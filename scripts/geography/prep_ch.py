import json, io, glob, re, os, sys, collections
# usage: prep_ch.py Gxx   -> dedup/cand_Gxx_NN.txt (pairs to judge) ; after judging run mkau.py Gxx
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1]
m = {}
for f in sorted(glob.glob('cls/out_*.txt')):
    for l in io.open(f, encoding='utf-8-sig'):
        p = [x.strip() for x in l.strip().split('|')]
        if len(p) == 2 and re.fullmatch(r'G\d{5}', p[0]): m[p[0]] = p[1]
json.dump(m, io.open('cls_map.json', 'w', encoding='utf-8'))
recs = {}
for ln in io.open('unified.jsonl', encoding='utf-8'):
    r = json.loads(ln); recs[r['gid']] = r
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = {}
for k, v in auto.items():
    for g in v[1:]: removed[g] = v[0]
gids = [g for g, c in m.items() if c == ch and g not in removed]
gset = set(gids)
pairs = [json.loads(l) for l in io.open('cand_pairs.jsonl', encoding='utf-8')]
pairs = [p for p in pairs if p['a'] in gset and p['b'] in gset]
pairs.sort(key=lambda p: p['a'])
os.makedirs('dedup', exist_ok=True)
def fmt(r):
    o = '  '.join('(%s) %s' % ('abcde'[i], t) for i, t in enumerate(r['opts'][:5]))
    return '%s [%s | %s]\n  %s\n  %s\n  ANS: %s' % (r['gid'], r['src'], r['tags'][:40], r['stem'].replace('\n', ' / '), o, r['ans'])
per = 130; n = 0
for i in range(0, len(pairs), per):
    chunk = pairs[i:i + per]; n += 1; ids = []
    for p in chunk:
        for k in (p['a'], p['b']):
            if k not in ids: ids.append(k)
    with io.open('dedup/cand_%s_%02d.txt' % (ch, n), 'w', encoding='utf-8') as f:
        f.write('QUESTIONS (ID order = position; the smaller ID is the earlier question)\n\n')
        for k in sorted(ids): f.write(fmt(recs[k]) + '\n\n')
        f.write('PAIRS (earlierID laterID)\n')
        for p in chunk: f.write('%s %s\n' % (p['a'], p['b']))
print(ch, 'questions after auto-dedup', len(gids), 'auto-removed in chapter', sum(1 for g, c in m.items() if c == ch and g in removed), 'pairs', len(pairs), 'cand files', n)
