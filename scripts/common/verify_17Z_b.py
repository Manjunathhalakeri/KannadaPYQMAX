import sys, re, glob, os
sp = sys.argv[1]
src = open(os.path.join(sp, 'parts17a', 'src_17Z_b.txt'), encoding='utf-8').read().split('\n')
out = []
files = sorted(glob.glob(os.path.join(sp, 'parts17k', 'src_17Z_b_*.txt')))
for i, f in enumerate(files):
    t = open(f, encoding='utf-8').read().rstrip('\n').split('\n')
    if i: out.append('')
    out += t
while src and src[-1] == '': src.pop()
def kind(l):
    if l.startswith('=== '): return l
    m = re.match(r'^(\([A-D]\) |ANS: \([A-D]\)|E: |T: |I: |S: |\d+\. |List-I:|List-II:|Codes:)', l)
    if m: return m.group(1)
    return 'BLANK' if l == '' else 'TEXT'
print('files', len(files), 'src lines', len(src), 'out lines', len(out))
ok = len(src) == len(out)
for n, (a, b) in enumerate(zip(src, out), 1):
    if kind(a) != kind(b):
        ok = False; print('MISMATCH line', n, repr(kind(a)), repr(kind(b)))
    for mk in ('**', '!!'):
        if a.count(mk) != b.count(mk):
            ok = False; print('MARKUP', mk, 'line', n, a.count(mk), b.count(mk))
    if re.findall(r'\d+', a) != re.findall(r'\d+', b) and kind(a) not in ('TEXT',):
        da, db = sorted(re.findall(r'\d+', a)), sorted(re.findall(r'\d+', b))
        if da != db: print('NUMDIFF line', n, set(da) ^ set(db))
# ANS equals option
ent = None; opts = {}
for l in out:
    if l.startswith('=== '): ent = l; opts = {}
    m = re.match(r'^\(([A-D])\) (.*)$', l)
    if m: opts[m.group(1)] = m.group(2)
    m = re.match(r'^ANS: \(([A-D])\) (.*)$', l)
    if m:
        if len(opts) != 4 or opts.get(m.group(1)) != m.group(2):
            ok = False; print('ANS/OPT problem', ent)
bad = [n for n, l in enumerate(out, 1) if '—' in l or '–' in l or re.search(r'[೦-೯]', l)]
print('dash/kannada-digit lines', bad)
inner = [n for n, l in enumerate(out, 1) if re.search(r'.\([A-D]\)', l) and not l.startswith(('ANS: ', 'ಪ್ರತಿಪಾದನೆ (A)'))]
print('inner (A)-(D) lines', inner)
print('=== src', sum(l.startswith('=== ') for l in src), 'out', sum(l.startswith('=== ') for l in out))
print('ANS src', sum(l.startswith('ANS: ') for l in src), 'out', sum(l.startswith('ANS: ') for l in out))
print('OK' if ok else 'FAIL')
