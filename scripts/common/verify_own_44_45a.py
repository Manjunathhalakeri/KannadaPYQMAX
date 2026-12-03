import sys, re, glob, os
SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
stem = sys.argv[1]
src = open(os.path.join(SP, 'm07', 'src_%s.txt' % stem), encoding='utf-8').read().split('\n')
kf = sorted(glob.glob(os.path.join(SP, 'k07', 'src_%s_[0-9][0-9].txt' % stem)))
kn = []
for f in kf:
    kn += open(f, encoding='utf-8').read().rstrip('\n').split('\n') + ['']
while src and src[-1] == '': src.pop()
while kn and kn[-1] == '': kn.pop()

def entries(lines):
    out = []; cur = None; head = []
    for l in lines:
        if l.startswith('=== '):
            cur = [l]; out.append(cur)
        elif cur is None:
            head.append(l)
        else:
            cur.append(l)
    return head, out

sh, se = entries(src); kh, ke = entries(kn)
errs = []
if len(sh) != len(kh): errs.append('heading lines differ %d %d' % (len(sh), len(kh)))
if len(se) != len(ke): errs.append('entry count %d vs %d' % (len(se), len(ke)))
def kind(l):
    for p in ('E: ', 'T: ', 'S: ', 'ANS: '):
        if l.startswith(p): return p
    if re.match(r'^\([A-D]\) ', l): return l[:3]
    if l == '': return ''
    return 'stem'
for a, b in zip(se, ke):
    id_ = a[0]
    if a[0] != b[0]: errs.append('header differs ' + a[0])
    ka = [kind(x) for x in a]; kb = [kind(x) for x in b]
    if ka != kb: errs.append('%s structure differs' % id_)
    for tok in ('**', '!!'):
        for i, (x, y) in enumerate(zip(a, b)):
            if x.count(tok) != y.count(tok): errs.append('%s line %d %s count %d vs %d' % (id_, i, tok, x.count(tok), y.count(tok)))
    for x, y in zip(a, b):
        if re.findall(r'Q\{\{[^}]*\}\}', x) != re.findall(r'Q\{\{[^}]*\}\}', y): errs.append(id_ + ' Q ref')
    opts = {l[1]: l[4:] for l in b if re.match(r'^\([A-D]\) ', l)}
    for l in b:
        if l.startswith('ANS: '):
            m = re.match(r'^ANS: \(([A-D])\) (.*)$', l)
            if not m: errs.append(id_ + ' ANS fmt'); continue
            if opts.get(m.group(1)) != m.group(2): errs.append(id_ + ' ANS text != option')
    sans = [l for l in a if l.startswith('ANS: ')][0][6]
    kans = [l for l in b if l.startswith('ANS: ')][0][6]
    if sans != kans: errs.append(id_ + ' ANS letter differs')
    for l in b:
        if re.match(r'^\([A-D]\) ', l) or l.startswith('ANS: '): continue
        if re.search(r'\([A-D]\)', l): errs.append(id_ + ' capital letter bracket: ' + l[:50])
    for x, y in zip(a, b):
        if x.startswith('T: '):
            lx = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*', x)
            ly = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*', y)
            if lx != ly: errs.append(id_ + ' T labels')
            if x.count(' || ') != y.count(' || '): errs.append(id_ + ' T separator')
    for l in b:
        if '\u2014' in l: errs.append(id_ + ' em dash')
        if re.search(r'[\u0CE6-\u0CEF]', l): errs.append(id_ + ' kannada digits')
print(stem, 'src entries', len(se), 'kn entries', len(ke), 'errors', len(errs))
for e in errs: print(' ', e)
