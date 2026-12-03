import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
inp = open(sys.argv[2], encoding='utf-8').read()
print('input entries', inp.count('\n=== ') + (1 if inp.startswith('=== ') else 0))
blocks = [b for b in re.split(r'\n(?==== )', t.strip()) if b.strip()]
print('output entries', len(blocks), 'header lines', len(re.findall(r'^=== ', t, re.M)))
ids = []
for b in blocks:
    lines = b.split('\n')
    gid = lines[0].split('|')[0].replace('===', '').strip()
    ids.append(gid)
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
        if re.search(r'\([A-E]\)', l): errs.append('cap bracket: ' + l[:60])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\*', part): errs.append('bad T label')
    if errs: print(gid, errs)
print(ids)
