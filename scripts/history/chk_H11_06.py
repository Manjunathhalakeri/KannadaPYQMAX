import re, sys
d = sys.argv[1]
inp = open(d + r'\in_H11_06.txt', encoding='utf-8').read()
out = open(d + r'\out_H11_06.txt', encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'\n(?==== )', out.strip()) if b.strip()]
print('in', n_in, 'out', len(blocks))
ids_in = re.findall(r'^=== (\S+)', inp, re.M)
ids_out = [re.match(r'=== (\S+)', b).group(1) for b in blocks]
print('order ok', ids_in == ids_out)
for b in blocks:
    lines = b.split('\n')
    gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    prob = []
    if len(opts) not in (4, 5): prob.append('opts %d' % len(opts))
    if len(ans) != 1: prob.append('ans count')
    else:
        m = re.match(r'ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): prob.append('ans mismatch')
    if not es: prob.append('no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: )', l): continue
        if l.startswith('ಪ್ರತಿಪಾದನೆ (A):') or l.startswith('ಕಾರಣ (R):'): continue
        if re.search(r'\([A-Z]\)', l): prob.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: prob.append('pipe in mnemonic')
    if prob: print(gid, prob)
print('done')
