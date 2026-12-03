import sys, re, glob, io
src_path, k_dir, stem = sys.argv[1], sys.argv[2], sys.argv[3]
out = io.open(sys.stdout.fileno(), 'w', encoding='utf-8', closefd=False)
src = io.open(src_path, encoding='utf-8').read().split('\n')
tr = []
files = sorted(glob.glob(k_dir + '\\src_' + stem + '_[0-9][0-9].txt'))
for f in files:
    t = io.open(f, encoding='utf-8-sig').read()
    if '\r' in t: out.write('CR in ' + f + '\n')
    tr += t.split('\n')
    if tr and tr[-1] == '': tr.pop()
if src and src[-1] == '': src.pop()
out.write('files %d, src lines %d, tr lines %d\n' % (len(files), len(src), len(tr)))
def kind(l):
    if l.startswith('### ') or l.startswith('## '): return 'H'
    if l.startswith('=== '): return 'ID'
    m = re.match(r'\(([A-D])\) ', l)
    if m: return 'O' + m.group(1)
    if l.startswith('ANS: '): return 'ANS'
    for p in ('E: ', 'T: ', 'S: '):
        if l.startswith(p): return p[0]
    if l == '': return 'B'
    return 'STEM'
ks, kt = [kind(l) for l in src], [kind(l) for l in tr]
if ks != kt:
    for i, (a, b) in enumerate(zip(ks, kt)):
        if a != b:
            out.write('first structure mismatch at line %d: %s vs %s\n' % (i + 1, a, b)); break
else:
    out.write('structure identical\n')
opts = {}
for i, (s, t) in enumerate(zip(src, tr)):
    k = kind(s)
    if k == 'ID':
        if s != t: out.write('ID differs line %d\n' % (i + 1))
        opts = {}
    if kind(t).startswith('O'): opts[t[1]] = t[4:]
    if kind(t) == 'ANS':
        m = re.match(r'ANS: \(([A-D])\) (.*)$', t)
        ms = re.match(r'ANS: \(([A-D])\)', s)
        if not m or m.group(1) != ms.group(1) or opts.get(m.group(1)) != m.group(2):
            out.write('ANS mismatch line %d\n' % (i + 1))
    if k in ('E', 'T', 'S', 'STEM', 'H') or k.startswith('O'):
        body = t
        if k.startswith('O') : body = t[4:]
        if kind(t) == 'ANS': body = ''
        if re.search(r'\([A-D]\)', body): out.write('capital option letter line %d\n' % (i + 1))
        if s.count('**') != t.count('**'): out.write('bold count line %d: %d vs %d\n' % (i + 1, s.count('**'), t.count('**')))
        if t.count('**') % 2: out.write('odd bold line %d\n' % (i + 1))
        if set(re.findall(r'Q\{\{\w+\}\}', s)) != set(re.findall(r'Q\{\{\w+\}\}', t)): out.write('Qref line %d\n' % (i + 1))
        if '—' in t: out.write('em-dash line %d\n' % (i + 1))
        if re.search(r'[೦-೯]', t): out.write('kannada digit line %d\n' % (i + 1))
        if t.count('(') != t.count(')'): out.write('paren imbalance line %d\n' % (i + 1))
        if sorted(re.findall(r'\d+', s)) != sorted(re.findall(r'\d+', t)):
            out.write('digits differ line %d: src-only %s tr-only %s\n' % (i + 1, sorted(set(re.findall(r'\d+', s)) - set(re.findall(r'\d+', t))), sorted(set(re.findall(r'\d+', t)) - set(re.findall(r'\d+', s)))))
    if k == 'T':
        labs = lambda x: re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*| \|\| ', x)
        if labs(s) != labs(t): out.write('T labels line %d\n' % (i + 1))
out.write('done\n')
