import re, sys
d = sys.argv[1]
out = d + r'\out_H26_24.txt'
part = d + r'\part_H26_24_d.txt'
t = open(out, encoding='utf-8').read()
if '=== H18313' not in t:
    if not t.endswith('\n\n'):
        t = t.rstrip('\n') + '\n\n'
    t += open(part, encoding='utf-8').read()
    open(out, 'w', encoding='utf-8').write(t)
inp = open(d + r'\in_H26_24.txt', encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'\n\s*\n(?==== )', t.strip()) if b.strip()]
print('input', n_in, 'output', len(blocks))
gids = re.findall(r'^=== (H\d+)', t, re.M)
print('dups', [g for g in set(gids) if gids.count(g) > 1])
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
        if re.search(r'\([A-Z]\)', l): errs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
