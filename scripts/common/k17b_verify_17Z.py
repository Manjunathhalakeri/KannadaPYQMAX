import re, glob, sys
SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad'
def rd(p):
    return open(p, encoding='utf-8').read().split('\n')
def entries(lines):
    out = []; cur = None
    for l in lines:
        if l.startswith('=== '):
            cur = [l]; out.append(cur)
        elif cur is not None:
            cur.append(l)
    return out
def sig(e):
    d = {}
    d['hdr'] = e[0]
    d['opts'] = [l[:3] for l in e if re.match(r'^\([A-D]\) ', l)]
    d['ans'] = [l for l in e if l.startswith('ANS: ')]
    d['E'] = sum(1 for l in e if l.startswith('E: '))
    d['S'] = sum(1 for l in e if l.startswith('S: '))
    d['T'] = [l for l in e if l.startswith('T: ')]
    return d
bad = 0
for stem in ['17Z_a', '17Z_b']:
    src = entries(rd(SP + r'\m17b\src_%s.txt' % stem))
    kl = []
    files = sorted(glob.glob(SP + r'\k17b\src_%s_[0-9][0-9].txt' % stem))
    for f in files:
        kl += rd(f)
    k = entries(kl)
    print(stem, 'src', len(src), 'kn', len(k), 'chunks', len(files))
    if len(src) != len(k):
        bad += 1
    for s, t in zip(src, k):
        a, b = sig(s), sig(t)
        if a['hdr'] != b['hdr']:
            print('HDR', a['hdr'], b['hdr']); bad += 1
        for key in ['opts', 'E', 'S']:
            if a[key] != b[key]:
                print('MISMATCH', key, a['hdr']); bad += 1
        if len(a['ans']) != len(b['ans']):
            print('ANS count', a['hdr']); bad += 1
        else:
            for x in b['ans']:
                m = re.match(r'^ANS: \(([A-D])\) (.*)$', x)
                if not m: print('ANS fmt', a['hdr']); bad += 1; continue
                opt = [l for l in t if l.startswith('(%s) ' % m.group(1))]
                if not opt or opt[0][4:] != m.group(2):
                    print('ANS text', a['hdr']); bad += 1
        # src ans letter
        sa = re.match(r'^ANS: \(([A-D])\)', a['ans'][0]).group(1)
        ta = re.match(r'^ANS: \(([A-D])\)', b['ans'][0]).group(1)
        if sa != ta: print('ANS letter', a['hdr']); bad += 1
        # T labels
        if len(a['T']) != len(b['T']): print('T count', a['hdr']); bad += 1
        elif a['T']:
            la = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )', a['T'][0])
            lb = re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )', b['T'][0])
            if la != lb: print('T labels', a['hdr'], la, lb); bad += 1
        # bold count parity
        ba = sum(l.count('**') for l in s); bb = sum(l.count('**') for l in t)
        if bb % 2: print('odd bold', a['hdr']); bad += 1
        # stray (A)-(D)
        for l in t:
            if not re.match(r'^\([A-D]\) ', l) and not l.startswith('ANS: ') and re.search(r'\([A-D]\)', l) and not re.match(r'^(ಪ್ರತಿಪಾದನೆ|ಕಾರಣ) \([AR]\):', l):
                print('stray option marker', a['hdr'], l[:60]); bad += 1
        # brackets of single capital
        for l in t:
            if re.search(r'\((?:A|B|C|D)\)', l) and not re.match(r'^\([A-D]\) |^ANS: |^ಪ್ರತಿಪಾದನೆ|^ಕಾರಣ', l):
                pass
        if '\u2014' in ''.join(t) or '\u2013' in ''.join(t): print('dash', a['hdr']); bad += 1
        # line counts in stem
        def stemlines(e):
            n = 0
            for l in e[1:]:
                if re.match(r'^\([A-D]\) ', l): break
                n += 1
            return n
        if stemlines(s) != stemlines(t): print('stem lines', a['hdr'], stemlines(s), stemlines(t)); bad += 1
        # E/S/T ordering of prefixes
        pa = [l[:2] for l in s if re.match(r'^[EST]: ', l)]
        pb = [l[:2] for l in t if re.match(r'^[EST]: ', l)]
        if pa != pb: print('prefix order', a['hdr']); bad += 1
print('BAD', bad)
