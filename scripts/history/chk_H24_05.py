import re, sys
inp = open(sys.argv[1], encoding='utf-8').read()
out = open(sys.argv[2], encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'^(?==== )', out, flags=re.M) if b.strip()]
print('input', n_in, 'output', len(blocks))
for b in blocks:
    lines = b.strip('\n').split('\n')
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
    for l in lines[1:]:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        s = l.replace('ಪ್ರತಿಪಾದನೆ (A)', '').replace('ಕಾರಣ (R)', '')
        if re.search(r'\([A-Z]\)', s): errs.append('cap bracket: ' + l[:60])
    for l in lines:
        if l.startswith('T: ') and '**Mnemonic:**' in l:
            mn = l.split('**Mnemonic:**')[1].split(' || ')[0]
            if '|' in mn: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
