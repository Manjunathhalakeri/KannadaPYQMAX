import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', t.strip()) if b.strip()]
print('entries', len(blocks))
for b in blocks:
    lines = b.split('\n')
    gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if '|' in p: errs.append('pipe in T part')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\* ', p): errs.append('bad T label')
    if errs: print(gid, errs)
print('done')
