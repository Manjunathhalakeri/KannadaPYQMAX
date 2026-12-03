import re, sys
inp, out = sys.argv[1], sys.argv[2]
ids_in = re.findall(r'^=== (\S+)', open(inp, encoding='utf-8').read(), re.M)
txt = open(out, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', txt.strip()) if b.strip()]
ids_out = [re.match(r'=== (\S+)', b).group(1) for b in blocks]
print('in', len(ids_in), 'out', len(ids_out), 'order_ok', ids_in == ids_out)
for b in blocks:
    gid = ids_out[blocks.index(b)]
    lines = b.split('\n')
    opts = {m.group(1): m.group(2) for l in lines for m in [re.match(r'^\(([A-E])\) (.*)$', l)] if m}
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts=%d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in lines:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: ') or l.startswith('=== '): continue
        if re.search(r'\([A-Z]\)', l): errs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: errs.append('pipe in mnemonic')
                if not re.match(r'\*\*(Mnemonic|Elimination|Special point):\*\*', p): errs.append('bad T label')
    if errs: print(gid, ascii(errs))
print('done')
