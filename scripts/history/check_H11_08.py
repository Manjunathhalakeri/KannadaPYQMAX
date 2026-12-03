import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', t.strip()) if b.strip()]
print('entries', len(blocks), 'headers', t.count('\n=== ') + (1 if t.startswith('=== ') else 0))
gids = []
for b in blocks:
    L = b.split('\n')
    gid = L[0].split('|')[0].replace('===', '').strip()
    gids.append(gid)
    opts = {}
    for l in L:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in L if l.startswith('ANS: ')]
    es = [l for l in L if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in L:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:60])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if '|' in part: errs.append('pipe in T')
    if errs: print(gid, errs)
print(len(set(gids)), 'unique')
