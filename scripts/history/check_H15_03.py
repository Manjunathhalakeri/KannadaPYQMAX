import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
ents = [e for e in re.split(r'\n(?==== )', t.strip()) if e.strip()]
print('entries', len(ents))
for e in ents:
    L = e.split('\n'); gid = L[0]
    opts = {}
    for l in L:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in L if l.startswith('ANS: ')]
    es = [l for l in L if l.startswith('E: ')]
    prob = []
    if len(opts) not in (4, 5): prob.append('opts %d' % len(opts))
    if len(ans) != 1: prob.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): prob.append('ans mismatch')
    if not es: prob.append('no E')
    for l in L[1:]:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): prob.append('cap bracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: prob.append('pipe in mnemonic')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\*', part): prob.append('bad T label')
    if prob: print(gid, prob)
print('done')
