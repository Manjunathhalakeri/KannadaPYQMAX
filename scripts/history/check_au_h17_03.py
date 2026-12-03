import re, sys
inp, out = sys.argv[1], sys.argv[2]
n_in = sum(1 for l in open(inp, encoding='utf-8') if l.startswith('=== '))
txt = open(out, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', txt.strip()) if b.strip()]
print('input', n_in, 'output', len(blocks))
gids_in = [l.split('|')[0][4:].strip() for l in open(inp, encoding='utf-8') if l.startswith('=== ')]
gids_out = [b.split('\n')[0].split('|')[0][4:].strip() for b in blocks]
print('order ok', gids_in == gids_out)
for b in blocks:
    lines = b.split('\n')
    g = lines[0]
    opts = {m.group(1): m.group(2) for l in lines for m in [re.match(r'^\(([A-E])\) (.*)$', l)] if m}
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
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        if re.search(r'\([A-Z]\)', l): errs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(g, errs)
print('done')
