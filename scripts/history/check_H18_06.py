import re, sys
inp = open(sys.argv[1], encoding='utf-8').read()
out = open(sys.argv[2], encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'^(?==== )', out, flags=re.M) if b.strip()]
print('input', n_in, 'output', len(blocks))
for b in blocks:
    lines = b.strip().split('\n')
    gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    e = [l for l in lines if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not e: errs.append('no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
        if l.startswith('SEE:'): errs.append('SEE line')
    if errs: print(gid, errs)
print('done')
