import re, sys
inp, out = sys.argv[1], sys.argv[2]
n_in = sum(1 for l in open(inp, encoding='utf-8') if l.startswith('=== '))
txt = open(out, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', txt.strip('\n'))]
print('input', n_in, 'output', len(blocks))
opt_re = re.compile(r'^\(([A-E])\) (.*)$')
for b in blocks:
    lines = b.split('\n')
    gid = lines[0]
    opts = {}
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    for l in lines:
        m = opt_re.match(l)
        if m: opts[m.group(1)] = m.group(2)
    errs = []
    if len(opts) not in (4, 5): errs.append('opts=%d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ANS mismatch')
    if not es: errs.append('no E')
    for l in lines:
        if opt_re.match(l) or l.startswith('ANS: '): continue
        if re.search(r'\([A-Z]\)', l): errs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
