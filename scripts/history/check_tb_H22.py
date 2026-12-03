import re, sys
d = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\book\H22'
main = d + r'\extras_tb.md'
part = d + r'\extras_tb_part2.md'
import os
if os.path.exists(part):
    a = open(main, encoding='utf-8').read().rstrip('\n') + '\n'
    b = open(part, encoding='utf-8').read()
    open(main, 'w', encoding='utf-8').write(a + b)
    os.remove(part)
src = open(d + r'\src_H22.txt', encoding='utf-8-sig').read()
gids = set(re.findall(r'^=== (H\d+)', src, re.M))
txt = open(main, encoding='utf-8').read()
ids = re.findall(r'^## after=(\S+)', txt, re.M)
missing = [i for i in ids if i not in gids]
dups = sorted({i for i in ids if ids.count(i) > 1})
blocks = re.split(r'^## after=', txt, flags=re.M)[1:]
mm = sum(1 for b in blocks if '@mindmap' in b)
bad = []
for b in blocks:
    gid = b.split('\n', 1)[0]
    if '@mindmap' in b:
        brs = [l for l in b.splitlines() if l.startswith('- ')]
        if not 3 <= len(brs) <= 6: bad.append((gid, 'branches', len(brs)))
        for l in brs:
            lab, _, leaves = l[2:].partition(': ')
            if ':' in lab or len(lab.split()) > 4: bad.append((gid, 'label', lab))
            lv = leaves.split(';')
            if not 1 <= len(lv) <= 4: bad.append((gid, 'leafcount', lab))
            for x in lv:
                if len(x.split()) > 7: bad.append((gid, 'leaf', x))
        if '|' in b: bad.append((gid, 'pipe'))
    else:
        rows = [l for l in b.splitlines() if l.startswith('|')]
        n = len(rows) - 2
        cols = rows[0].count('|') - 1
        if not 3 <= n <= 9 or not 2 <= cols <= 4: bad.append((gid, 'table', n, cols))
        for r in rows:
            if r.count('|') - 1 != cols: bad.append((gid, 'colmismatch', r[:40]))
if '\u2014' in txt: bad.append(('emdash',))
print('blocks', len(ids), 'tables', len(ids) - mm, 'mindmaps', mm)
print('missing', missing, 'dups', dups)
print('issues', bad)
