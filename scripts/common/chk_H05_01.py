import re, sys
p = sys.argv[1]
inp = sys.argv[2]
t = open(p, encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', open(inp, encoding='utf-8').read(), re.M))
ents = [e for e in re.split(r'\n(?==== )', t.strip())]
print('input', n_in, 'output', len(ents))
for e in ents:
    lines = e.split('\n')
    gid = lines[0]
    opts = [l for l in lines if re.match(r'^\([A-E]\) ', l)]
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        if ans[0][5:] not in opts: errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in lines:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
