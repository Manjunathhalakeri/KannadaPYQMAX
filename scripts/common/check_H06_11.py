import sys, re
d = sys.argv[1]
p3 = open(d + r'\part3_H06_11.txt', encoding='utf-8').read()
out = d + r'\out_H06_11.txt'
txt = open(out, encoding='utf-8').read()
if '=== H08068' not in txt:
    open(out, 'a', encoding='utf-8').write(p3)
    txt = open(out, encoding='utf-8').read()
inp = open(d + r'\in_H06_11.txt', encoding='utf-8').read()
n_in = len(re.findall(r'^=== ', inp, re.M))
blocks = [b for b in txt.split('\n\n') if b.strip()]
print('input', n_in, 'output', len(blocks), 'headers', len(re.findall(r'^=== ', txt, re.M)))
order_in = re.findall(r'^=== (\S+)', inp, re.M)
order_out = re.findall(r'^=== (\S+)', txt, re.M)
print('order ok', [g for g in order_in if g != 'H17745'] == order_out)
for b in blocks:
    lines = b.split('\n')
    gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r'^\(([A-E])\) (.*)$', l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith('ANS: ')]
    es = [l for l in lines if l.startswith('E: ')]
    errs = []
    if len(opts) not in (4, 5): errs.append('opts %d' % len(opts))
    if len(ans) != 1: errs.append('ans count')
    else:
        m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append('ans mismatch')
    if not es: errs.append('no E')
    for l in lines:
        if re.match(r'^(\([A-E]\) |ANS: |ಪ್ರತಿಪಾದನೆ \(A\)|ಕಾರಣ \(R\))', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
