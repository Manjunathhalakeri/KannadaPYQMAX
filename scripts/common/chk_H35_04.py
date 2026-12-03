import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
if t.startswith('﻿'): print('BOM!')
ents = [e for e in re.split(r'\n(?==== )', t.strip()) if e.strip()]
print('entries', len(ents))
for e in ents:
    lines = e.split('\n'); gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not any(l.startswith('E: ') for l in lines): errs.append('no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if '|' in part: errs.append('pipe in T')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\* ', part): errs.append('bad T label')
    if errs: print(gid, errs)
print('done')
