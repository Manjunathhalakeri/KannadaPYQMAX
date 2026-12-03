import sys, re
sys.stdout.reconfigure(encoding='utf-8')
out = sys.argv[1]
txt = open(out, encoding='utf-8').read()
ents = re.split(r'\n\s*\n(?==== )', txt.strip())
print('entries', len(ents), 'headers', len(re.findall(r'(?m)^=== ', txt)))
for e in ents:
    L = e.split('\n'); gid = L[0]
    opts = [l for l in L if re.match(r'^\([A-E]\) ', l)]
    ans = [l for l in L if l.startswith('ANS: ')]
    es = [l for l in L if l.startswith('E: ')]
    ot = [o[4:] for o in opts]
    if len(opts) not in (4, 5) or len(ans) != 1 or not es or ans[0][9:] not in ot:
        print('BAD', gid, len(opts), len(ans))
    for l in L:
        if re.match(r'^\([A-E]\) ', l) or l.startswith('ANS: ') or l.startswith('ಪ್ರತಿಪಾದನೆ (A):') or l.startswith('ಕಾರಣ (R):'):
            continue
        if re.search(r'\([A-Z]\)', l): print('CAPBR', gid, l[:60])
        if l.startswith('T: '):
            for part in l[3:].split(' || '):
                if '|' in part: print('PIPE', gid)
print('done')
