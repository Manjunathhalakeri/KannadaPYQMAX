import re, sys
inp, out = sys.argv[1], sys.argv[2]
n_in = sum(1 for l in open(inp, encoding='utf-8') if l.startswith('=== '))
txt = open(out, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', txt.strip()) if b.strip()]
print('input', n_in, 'output', len(blocks), 'header lines', txt.count('\n=== ') + (1 if txt.startswith('=== ') else 0))
for b in blocks:
    lines = b.split('\n')
    gid = lines[0]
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
        if l.startswith('ಪ್ರತಿಪಾದನೆ (A):') or l.startswith('ಕಾರಣ (R):'): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
