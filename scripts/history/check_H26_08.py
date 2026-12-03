import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
if t.startswith('﻿'): print('BOM!')
ents = [e for e in re.split(r'(?m)^(?==== )', t) if e.strip()]
print('entries', len(ents))
for e in ents:
    L = e.strip('\n').split('\n')
    gid = L[0]
    opts = {}
    for l in L:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in L if l.startswith('ANS: ')]
    es = [l for l in L if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in L:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        l2 = re.sub(r'(ಪ್ರತಿಪಾದನೆ \(A\)|ಕಾರಣ \(R\))', '', l)
        if re.search(r'\([A-Z]\)', l2): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\*', part): errs.append('bad T label')
    if errs: print(gid, errs)
print('done')
