import re, glob, sys
SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
tot = 0
for stem in ['234_a', '235_a', '23Z_a', '23Z_b']:
    src = open(f'{SP}\\m23\\src_{stem}.txt', encoding='utf-8').read().split('\n')
    files = sorted(glob.glob(f'{SP}\\k23\\src_{stem}_[0-9][0-9].txt'))
    kn = []
    for f in files:
        kn += open(f, encoding='utf-8').read().rstrip('\n').split('\n')
    def cnt(lines):
        c = {}
        for k, p in [('hdr', '=== '), ('ans', 'ANS: '), ('E', 'E: '), ('T', 'T: '), ('S', 'S: '), ('H', '#')]:
            c[k] = sum(1 for l in lines if l.startswith(p))
        for L in 'ABCD':
            c['opt' + L] = sum(1 for l in lines if l.startswith(f'({L}) '))
        c['blank'] = sum(1 for l in lines if l.strip() == '')
        return c
    a, b = cnt(src), cnt(kn)
    print(stem, len(files), 'chunks', 'OK' if a == b else 'MISMATCH', a if a != b else '', b if a != b else '')
    tot += b['hdr']
    # header identity
    sh = [l for l in src if l.startswith('=== ')]
    kh = [l for l in kn if l.startswith('=== ')]
    if sh != kh: print('  header diff')
    # ANS vs options, T labels, bold counts, line-structure
    cur = {}
    for l in kn:
        if l.startswith('=== '): cur = {}
        m = re.match(r'^\(([A-D])\) (.*)$', l)
        if m: cur[m.group(1)] = m.group(2)
        m = re.match(r'^ANS: \(([A-D])\) (.*)$', l)
        if m and cur.get(m.group(1)) != m.group(2): print('  ANS mismatch', l[:60])
    # per-entry prefix sequence
    def seq(lines):
        out = []
        for l in lines:
            m = re.match(r'^(=== \S+|ANS: \(.\)|\(.\) |E: |T: |S: |#+ )', l)
            out.append(m.group(1)[:8] if m else '-')
        return out
    ss, ks = seq(src), seq(kn)
    # compare ignoring '-' stem lines count by entry using headers
    def entries(lines):
        d = {}; cur = None
        for l in lines:
            if l.startswith('=== '): cur = l.split()[1]; d[cur] = []
            elif cur: d[cur].append(l)
        return d
    se, ke = entries(src), entries(kn)
    for k in se:
        if k not in ke: print('  missing', k); continue
        def sig(ls):
            return [re.match(r'^(ANS: \(.\)|\(.\) |E: |T: |S: )', l).group(1) if re.match(r'^(ANS: \(.\)|\(.\) |E: |T: |S: )', l) else '-' for l in ls]
        if sig(se[k]) != sig(ke[k]): print('  structure diff', k, len(se[k]), len(ke[k]))
        # bold marker parity
        sb = sum(l.count('**') for l in se[k]); kb = sum(l.count('**') for l in ke[k])
        if sb != kb: print('  bold count diff', k, sb, kb)
        for l in ke[k]:
            if l.startswith('T: '):
                labs = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*', l)
                srcl = [x for x in se[k] if x.startswith('T: ')][0]
                sl = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*', srcl)
                if labs != sl or l.count(' || ') != srcl.count(' || '): print('  T labels diff', k)
        # Q refs, digits of em dash
        for l in ke[k]:
            if '\u2014' in l or '\u2013' in l: print('  dash', k)
    # stray (A)-(D) elsewhere
    for l in kn:
        if re.search(r'\([A-D]\)', l) and not re.match(r'^\([A-D]\) ', l) and not l.startswith(('ANS:', 'ಪ್ರತಿಪಾದನೆ (A)')):
            print('  stray (X):', l[:80])
print('total entries', tot)
