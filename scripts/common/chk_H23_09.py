import re, sys
d = sys.argv[1]
inp = open(d + r'\in_H23_09.txt', encoding='utf-8').read()
out = open(d + r'\out_H23_09.txt', encoding='utf-8').read()
n_in = len([l for l in inp.splitlines() if l.startswith('=== ')])
blocks = [b for b in re.split(r'\n(?==== )', out.strip()) if b.strip()]
print('input', n_in, 'output', len(blocks))
ids = [b.splitlines()[0].split('|')[0][4:].strip() for b in blocks]
inids = [l.split('|')[0][4:].strip() for l in inp.splitlines() if l.startswith('=== ')]
print('missing', [i for i in inids if i not in ids])
for b in blocks:
    L = b.splitlines()
    gid = L[0]
    opts = {}
    for l in L:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in L if l.startswith('ANS: ')]
    es = [l for l in L if l.startswith('E: ')]
    if len(opts) not in (4, 5): print('OPTS', gid, len(opts))
    if len(ans) != 1: print('ANS count', gid)
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): print('ANS mismatch', gid)
    if not es: print('NO E', gid)
    for l in L:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        if re.search(r'\([A-Z]\)', l): print('CAPBRACKET', gid, l[:60])
        if l.startswith('T: '):
            for p in l[3:].split(' || '):
                if '|' in p: print('PIPE', gid)
print('done')
