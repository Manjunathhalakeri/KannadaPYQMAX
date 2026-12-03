import sys, re, glob, os
SP = sys.argv[1]
stem = sys.argv[2]
src = open(os.path.join(SP, 'parts17a', 'src_%s.txt' % stem), encoding='utf-8').read().split('\n')
out = []
files = sorted(glob.glob(os.path.join(SP, 'parts17k', 'src_%s_*.txt' % stem)))
sys.stdout.reconfigure(encoding='utf-8')
for f in files:
    ls = open(f, encoding='utf-8').read().split('\n')
    while ls and ls[-1] == '': ls.pop()
    if out: out.append('')
    out += ls
while src and src[-1] == '': src.pop()
while out and out[-1] == '': out.pop()
print('chunks', len(files), 'src lines', len(src), 'out lines', len(out))
def kind(l):
    m = re.match(r'^(=== |\([A-D]\) |ANS: \([A-D]\) |E: |T: |I: |S: |\d+\. |### |## )', l)
    if m: return m.group(1) if not m.group(1)[0].isdigit() else l.split('.')[0] + '.'
    return 'BLANK' if l == '' else 'TEXT'
ok = True
for i, (a, b) in enumerate(zip(src, out), 1):
    if kind(a) != kind(b):
        print('KIND MISMATCH line', i, repr(a[:50]), repr(b[:50])); ok = False
    if a.startswith('=== ') and a != b:
        print('HEADER DIFF', i); ok = False
    for tok in ('**', '!!', 'Q{{'):
        if a.count(tok) != b.count(tok):
            print('MARKUP', tok, 'line', i, a.count(tok), b.count(tok)); ok = False
    if re.findall(r'\d+', a) != re.findall(r'\d+', b) and sorted(re.findall(r'\d+', a)) != sorted(re.findall(r'\d+', b)):
        print('NUMS line', i, sorted(set(re.findall(r'\d+', a)) ^ set(re.findall(r'\d+', b))))
    if '—' in b or '–' in b:
        print('DASH line', i); ok = False
    if re.search(r'[೦-೯]', b):
        print('KANNADA DIGIT line', i); ok = False
if len(src) != len(out): ok = False
# entries
ents = '\n'.join(out).split('\n\n')
print('entries', len(ents), 'src === ', sum(l.startswith('=== ') for l in src), 'out ===', sum(l.startswith('=== ') for l in out),
      'src ANS', sum(l.startswith('ANS: ') for l in src), 'out ANS', sum(l.startswith('ANS: ') for l in out))
for e in ents:
    ls = e.split('\n')
    opts = {l[1]: l[4:] for l in ls if re.match(r'^\([A-D]\) ', l)}
    ans = [l for l in ls if l.startswith('ANS: ')]
    if len(opts) != 4 or len(ans) != 1:
        print('BAD ENTRY', ls[0]); ok = False; continue
    m = re.match(r'^ANS: \(([A-D])\) (.*)$', ans[0])
    if opts[m.group(1)] != m.group(2):
        print('ANS TEXT MISMATCH', ls[0]); ok = False
print('OK' if ok else 'FAIL')
