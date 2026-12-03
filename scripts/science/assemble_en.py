import json, io, re, os, sys, glob, subprocess
# usage: assemble_ch.py Gxx -> book/Gxx/{src_Gxx.txt, dd.txt, meta.txt, extras_tb.md, q_/a_/points_ via conv.py}
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1]
T = json.load(io.open('au/topics_%s.json' % ch, encoding='utf-8'))
topics = {int(k): v for k, v in T['topics'].items()}; sub = T['sub']
n = T['files']
entries = []   # (gid, text)
bad = []
for i in range(1, n + 1):
    f = 'au_en/out_%s_%02d.txt' % (ch, i)
    if not os.path.exists(f): bad.append('missing ' + f); continue
    txt = io.open(f, encoding='utf-8-sig').read()
    for blk in re.split(r'\n(?====\s)', '\n' + txt):
        blk = blk.strip('\n')
        m = re.match(r'^=== (G\d{5}) \|', blk)
        if m: entries.append((m.group(1), blk))
# sanity checks
final = []
for gid, blk in entries:
    L = blk.split('\n')
    opts = [x for x in L if re.match(r'^\([A-E]\) ', x)]
    ans = [x for x in L if x.startswith('ANS: ')]
    ok = 4 <= len(opts) <= 5 and len(ans) == 1 and any(x.startswith('E: ') for x in L)
    if ok:
        mm = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        ok = bool(mm) and any(x == '(%s) %s' % (mm.group(1), mm.group(2)) for x in opts)
    if not ok: bad.append('bad entry ' + gid); continue
    final.append((gid, blk))
order = {g: i for i, g in enumerate(T['order'])}
final.sort(key=lambda x: order.get(x[0], 10 ** 6))
os.makedirs('book_en/%s' % ch, exist_ok=True)
chap = {}
for l in io.open('chapters.txt', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 2: chap[p[0]] = p[1]
num = int(ch[1:])
out = []; last = None
for gid, blk in final:
    s = sub.get(gid, max(topics))
    if s != last:
        kn, en = topics.get(s, ('', ''))
        out.append('### %d.%d %s' % (num, s, en)); out.append('')
        last = s
    out.append(blk); out.append('')
io.open('book_en/%s/src_%s.txt' % (ch, ch), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
ids = {g for g, _ in final}
with io.open('book_en/%s/dd.txt' % ch, 'w', encoding='utf-8') as f:
    for later, earlier in T['see'].items():
        if later in ids and earlier in ids: f.write('SEE | %s | %s | repeat\n' % (later, earlier))
_cn = chap.get(ch, ch); _m = re.search(r'\(([^()]*)\)\s*$', _cn); _cn = _m.group(1) if _m else _cn
title = 'Chapter %d: %s' % (num, _cn)
io.open('book_en/%s/meta.txt' % ch, 'w', encoding='utf-8').write(
    'title=%s\nsub=Previous-year questions from UPSC CSE, SSC, RRB, TGT/PGT, KPSC/KSP/KEA and other state exams, each followed by its answer and explanation.\ndoctitle=Science Chapter %d (English)\n' % (title, num))
io.open('book_en/%s/extras_tb.md' % ch, 'w', encoding='utf-8').write('')
r = subprocess.run(['python', '../conv.py', 'book_en/%s' % ch], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(ch, 'entries kept', len(final), 'of', len(entries), '| problems', bad[:10], len(bad)); print(r.stdout.strip()[-300:], r.stderr[-300:])


