import re, sys
src, ext = sys.argv[1], sys.argv[2]
ids = set(re.findall(r'^=== (\S+)', open(src, encoding='utf-8').read(), re.M))
txt = open(ext, encoding='utf-8').read()
after = re.findall(r'^## after=(\S+)', txt, re.M)
missing = [a for a in after if a not in ids]
dups = sorted({a for a in after if after.count(a) > 1})
blocks = re.split(r'^## after=', txt, flags=re.M)[1:]
nt = nm = 0
probs = []
for b in blocks:
    gid = b.split('\n', 1)[0]
    if '@mindmap' in b:
        nm += 1
        br = [l for l in b.splitlines() if l.startswith('- ')]
        if not 3 <= len(br) <= 6: probs.append((gid, 'branches', len(br)))
        for l in br:
            lab, leaves = l[2:].split(':', 1)
            if len(lab.split()) > 4: probs.append((gid, 'label', lab))
            ls = leaves.split(';')
            if not 1 <= len(ls) <= 4: probs.append((gid, 'leafcount', l))
            for lf in ls:
                if len(lf.split()) > 7: probs.append((gid, 'leaf', lf))
        if '|' in b: probs.append((gid, 'pipe'))
    else:
        nt += 1
        rows = [l for l in b.splitlines() if l.startswith('|')]
        cols = {l.count('|') - 1 for l in rows}
        if len(cols) != 1 or not 2 <= cols.pop() <= 4: probs.append((gid, 'cols'))
        if not 3 <= len(rows) - 2 <= 9: probs.append((gid, 'rows', len(rows) - 2))
if '—' in txt or '–' in txt: probs.append(('dash',))
print('blocks', len(after), 'tables', nt, 'mindmaps', nm)
print('missing', missing, 'dups', dups)
print('problems', probs)
