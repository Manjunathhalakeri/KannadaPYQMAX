import re, sys
inp, out = sys.argv[1], sys.argv[2]
n_in = sum(1 for l in open(inp, encoding='utf-8') if l.startswith('=== '))
txt = open(out, encoding='utf-8').read()
blocks = [b for b in re.split(r'\n(?==== )', txt.strip()) if b.strip()]
print('input', n_in, 'output', len(blocks), 'BOM' if txt.startswith('﻿') else '')
gids_in = [l.split('|')[0][4:].strip() for l in open(inp, encoding='utf-8') if l.startswith('=== ')]
gids_out = [b.split('\n')[0].split('|')[0][4:].strip() for b in blocks]
if gids_in != gids_out: print('GID order mismatch')
for b in blocks:
    lines = b.split('\n'); gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    if len(opts) not in (4, 5): print(gid, 'opts', len(opts))
    ans = [l for l in lines if l.startswith('ANS: ')]
    if len(ans) != 1: print(gid, 'ANS count'); continue
    m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
    if not m or opts.get(m.group(1)) != m.group(2): print(gid, 'ANS mismatch')
    if not any(l.startswith('E: ') for l in lines): print(gid, 'no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if re.search(r'\([A-Z]\)', l): print(gid, 'cap bracket:', l[:60])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if p.startswith('**Mnemonic:**') and '|' in p: print(gid, 'pipe in mnemonic')
                if not re.match(r'^\*\*(Mnemonic|Elimination|Special point):\*\*', p): print(gid, 'bad T label')
        if l.startswith('SEE'): print(gid, 'SEE line')
print('done')
