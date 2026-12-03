import io, re, os, glob, sys, subprocess, shutil
# Polity English pipeline: convert each old-format Kannada chapter folder to src grammar (md2src.py), then make en_in chunks
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = os.path.abspath('..')
KEYS = {}
for n in range(1, 27):
    if n == 17:
        KEYS['K17A'] = ('parts17mk', ['17a']); KEYS['K17B'] = ('k17b', ['17b'])
    else:
        KEYS['K%02d' % n] = ('k%02d' % n, ['15a', '15b'] if n == 15 else ['%02d' % n])
os.makedirs('en_in', exist_ok=True); os.makedirs('en_out', exist_ok=True); os.makedirs('en_launched', exist_ok=True)
nsrc = 0; nex = 0
for key, (d, ddn) in KEYS.items():
    out = os.path.join('book', key)
    if os.path.isdir(out): shutil.rmtree(out)
    r = subprocess.run(['python', os.path.join(W, 'md2src.py'), os.path.join(W, d), out], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(key, r.stdout.strip()[-80:], r.stderr.strip()[-120:])
    dd = []
    for nm in ddn:
        p = os.path.join(W, 'dedup', 'dd_%s.txt' % nm)
        if os.path.exists(p): dd.append(io.open(p, encoding='utf-8-sig').read().strip())
    io.open(os.path.join(out, 'dd.txt'), 'w', encoding='utf-8').write('\n'.join(dd) + '\n')
    # src chunks = one per src_<stem>.txt
    for f in sorted(glob.glob(os.path.join(out, 'src_*.txt'))):
        stem = os.path.basename(f)[4:-4]
        t = io.open(f, encoding='utf-8-sig').read().strip('\n') + '\n'
        io.open('en_in/%s_%s.txt' % (key, stem), 'w', encoding='utf-8').write(t); nsrc += 1
    # extras chunks
    srcd = os.path.join(W, d)
    tp = os.path.join(srcd, 'tables.md')
    parts_ = ([io.open(tp, encoding='utf-8-sig').read()] if os.path.exists(tp) else []) + [io.open(p, encoding='utf-8-sig').read() for p in sorted(glob.glob(os.path.join(srcd, 'extras_*.md')), key=lambda p: os.path.basename(p))]
    if parts_:
        txt = '\n'.join(parts_)
        blocks = [b for b in re.split(r'\n(?=## after=)', '\n' + txt) if b.strip()]
        cks = []; buf = []; size = 0
        for b in blocks:
            buf.append(b.strip('\n')); size += len(b.encode('utf-8'))
            if size > 26000: cks.append(buf); buf = []; size = 0
        if buf: cks.append(buf)
        for i, c in enumerate(cks, 1):
            io.open('en_in/X_%s_%02d.md' % (key, i), 'w', encoding='utf-8').write('\n\n'.join(c) + '\n'); nex += 1
print('src chunks', nsrc, 'extras chunks', nex)
