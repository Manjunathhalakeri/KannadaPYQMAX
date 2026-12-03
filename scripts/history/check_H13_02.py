import re, sys
base = sys.argv[1]
inp = open(base + r'\in_H13_02.txt', encoding='utf-8').read()
out = open(base + r'\out_H13_02.txt', encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'\n\s*\n(?==== )', out.strip()) if b.strip()]
print('input', n_in, 'output headers', len(re.findall(r'^=== ', out, re.M)), 'blocks', len(blocks))
ids_in = re.findall(r'^=== (\S+)', inp, re.M)
ids_out = re.findall(r'^=== (\S+)', out, re.M)
print('order ok', ids_in == ids_out)
for b in blocks:
    lines = b.split('\n')
    gid = lines[0].split()[1]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m:
            opts[m.group(1)] = m.group(2)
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
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: ') or l.startswith('=== '): continue
        if re.search(r'\([A-Z]+\)', l): errs.append('cap bracket: ' + l[:60])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
