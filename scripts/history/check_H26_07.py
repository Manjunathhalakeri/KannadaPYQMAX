import re, sys
inp, out = sys.argv[1], sys.argv[2]
n_in = sum(1 for l in open(inp, encoding='utf-8') if l.startswith('=== '))
txt = open(out, encoding='utf-8').read()
ents = [e for e in re.split(r'\n(?==== )', txt.strip()) if e.strip()]
print('input', n_in, 'output', len(ents))
for e in ents:
    lines = e.split('\n'); gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    if len(opts) not in (4, 5): print(gid, 'opts', len(opts))
    if len(ans) != 1: print(gid, 'ANS count'); continue
    m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
    if not m or opts.get(m.group(1)) != m.group(2): print(gid, 'ANS mismatch')
    if not any(l.startswith('E: ') for l in lines): print(gid, 'no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: |ಪ್ರತಿಪಾದನೆ \(A\)|ಕಾರಣ \(R\))', l): continue
        if re.search(r'\([A-Z]\)', l): print(gid, 'cap bracket:', l[:60])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: print(gid, 'pipe in mnemonic')
                if not re.match(r'\*\*(Mnemonic|Elimination|Special point):\*\*', p): print(gid, 'bad T label')
print('done')
