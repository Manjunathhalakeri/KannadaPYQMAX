import io, re, os, glob, sys
# usage: check_au.py [Gxx ...]  -> lists batches whose out entries + DROP lines != input entries
os.chdir(os.path.dirname(os.path.abspath(__file__)))
chs = sys.argv[1:] or ['G%02d' % n for n in range(1, 16)]
bad = []
for ch in chs:
    for f in sorted(glob.glob('au/in_%s_*.txt' % ch)):
        nn = re.search(r'_(\d\d)\.txt', f).group(1)
        n_in = len(re.findall(r'^=== G\d{5}', io.open(f, encoding='utf-8').read(), re.M))
        o = 'au/out_%s_%s.txt' % (ch, nn)
        if not os.path.exists(o): continue
        n_out = len(re.findall(r'^=== G\d{5}', io.open(o, encoding='utf-8-sig').read(), re.M))
        fl = 'au/flags_%s_%s.txt' % (ch, nn)
        n_drop = 0
        if os.path.exists(fl):
            n_drop = sum(1 for l in io.open(fl, encoding='utf-8-sig') if re.search(r'\|\s*DROP\b', l))
        if n_out + n_drop != n_in: bad.append((ch, nn, n_in, n_out, n_drop))
print('mismatched batches:', len(bad))
for b in bad: print('  %s_%s in=%d out=%d drop=%d' % b)
