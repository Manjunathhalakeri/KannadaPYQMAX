import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
ents = [e for e in re.split(r'\n(?==== )', t.strip()) if e.strip()]
print('entries', len(ents))
for e in ents:
    L = e.split('\n'); gid = L[0]
    opts = {}
    for l in L:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in L if l.startswith('ANS: ')]
    probs = []
    if len(opts) not in (4, 5): probs.append('opts %d' % len(opts))
    if len(ans) != 1: probs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): probs.append('ans mismatch')
    if not any(l.startswith('E: ') for l in L): probs.append('no E')
    for l in L[1:]:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): probs.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\* ', p): probs.append('T label')
                if p.startswith('**Mnemonic') and '|' in p: probs.append('pipe in mnemonic')
    if probs: print(gid, probs)
