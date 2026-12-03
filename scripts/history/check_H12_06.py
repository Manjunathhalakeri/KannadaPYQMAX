import re, sys
d = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\au'
inp = open(d + r'\in_H12_06.txt', encoding='utf-8').read()
out = open(d + r'\out_H12_06.txt', encoding='utf-8').read()
in_ids = re.findall(r'^=== (\S+)', inp, re.M)
out_ids = re.findall(r'^=== (\S+)', out, re.M)
print('in', len(in_ids), 'out', len(out_ids), 'dups', len(out_ids) - len(set(out_ids)))
print('missing', [i for i in in_ids if i not in out_ids])
order_ok = [i for i in in_ids if i in out_ids] == out_ids
print('order ok', order_ok)
for blk in re.split(r'\n(?==== )', out.strip()):
    lines = blk.split('\n')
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
        if re.match(r'^(\([A-E]\) |ANS: |ಪ್ರತಿಪಾದನೆ \(A\):|ಕಾರಣ \(R\):)', l): continue
        if re.search(r'\([A-Z]\)', l): errs.append('capbracket: ' + l[:40])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if part.startswith('**Mnemonic:**') and '|' in part: errs.append('pipe in mnemonic')
    if errs: print(gid, errs)
print('done')
