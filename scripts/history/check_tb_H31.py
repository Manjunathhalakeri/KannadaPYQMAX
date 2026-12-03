import re, sys
sys.stdout.reconfigure(encoding='utf-8')
src, ext = sys.argv[1], sys.argv[2]
ids = set(re.findall(r'^=== (\S+)', open(src, encoding='utf-8').read(), re.M))
txt = open(ext, encoding='utf-8').read()
if '—' in txt: print('EM-DASH present')
blocks = re.split(r'^## after=', txt, flags=re.M)[1:]
seen = set(); nt = nm = 0
for b in blocks:
    lines = [l for l in b.strip().split('\n') if l.strip()]
    gid = lines[0].strip()
    if gid not in ids: print('MISSING', gid)
    if gid in seen: print('DUP', gid)
    seen.add(gid)
    body = lines[2:]
    if body[0].startswith('@mindmap'):
        nm += 1
        c = body[0][len('@mindmap'):].strip()
        if not 2 <= len(c.split()) <= 5: print(gid, 'central words', len(c.split()))
        br = body[1:]
        if not 3 <= len(br) <= 6: print(gid, 'branches', len(br))
        for l in br:
            if '|' in l: print(gid, 'pipe')
            lab, _, rest = l[2:].partition(':')
            if len(lab.split()) > 4: print(gid, 'LABEL', len(lab.split()), lab)
            leaves = [x.strip() for x in rest.split(';')]
            if not 1 <= len(leaves) <= 4: print(gid, 'leaves', len(leaves), lab)
            for lf in leaves:
                if len(lf.split()) > 7: print(gid, 'LEAF', len(lf.split()), lf)
    else:
        nt += 1
        rows = [l for l in body if l.startswith('|')]
        ncol = rows[0].count('|') - 1
        if not 2 <= ncol <= 4: print(gid, 'cols', ncol)
        for r in rows:
            if r.count('|') - 1 != ncol: print(gid, 'colmismatch', r)
        if not 3 <= len(rows) - 2 <= 9: print(gid, 'rows', len(rows) - 2)
print('tables', nt, 'mindmaps', nm)
