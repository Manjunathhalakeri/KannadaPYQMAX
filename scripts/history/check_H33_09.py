import re, sys
inp = open(sys.argv[1], encoding='utf-8').read()
out = open(sys.argv[2], encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in re.split(r'\n\s*\n(?==== )', out.strip()) if b.strip()]
print('input', n_in, 'output headers', len(re.findall(r'^=== ', out, re.M)), 'blocks', len(blocks))
in_ids = re.findall(r'^=== (\S+)', inp, re.M)
out_ids = re.findall(r'^=== (\S+)', out, re.M)
print('order ok', in_ids == out_ids)
for b in blocks:
    lines = b.split('\n')
    gid = lines[0].split('|')[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    probs = []
    if len(opts) not in (4, 5): probs.append('opts %d' % len(opts))
    if len(ans) != 1: probs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): probs.append('ans mismatch')
    if not es: probs.append('no E')
    for l in lines:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: '): continue
        if l.startswith('ಪ್ರತಿಪಾದನೆ (A):') or l.startswith('ಕಾರಣ (R):'): continue
        if re.search(r'\([A-Z]\)', l): probs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: probs.append('pipe in mnemonic')
    if probs: print(gid, probs)
print('done')
