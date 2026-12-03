import io, re, os, glob, sys
# chunk the Kannada History sources into English-translation work units
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('en_in', exist_ok=True); os.makedirs('en_out', exist_ok=True); os.makedirs('en_launched', exist_ok=True)
PER = 22
nsrc = 0; nex = 0
for d in sorted(glob.glob('book/H??')):
    ch = os.path.basename(d)
    # ---- src chunks
    lines = io.open(d + '/src_%s.txt' % ch, encoding='utf-8-sig').read().split('\n')
    units = []; cur = []
    for l in lines:
        if l.startswith('=== ') and (cur and any(x.startswith('=== ') for x in cur)):
            # start of a new entry: trailing '### ' header lines (and blanks) of the previous unit belong to the new one
            tail = []
            while cur and (cur[-1].startswith('### ') or cur[-1] == ''):
                tail.insert(0, cur.pop())
            units.append(cur); cur = tail
        cur.append(l)
    if cur: units.append(cur)
    chunks = []; buf = []; n = 0
    for u in units:
        buf.extend(u); n += 1
        if n >= PER: chunks.append(buf); buf = []; n = 0
    if buf: chunks.append(buf)
    for i, c in enumerate(chunks, 1):
        io.open('en_in/%s_%02d.txt' % (ch, i), 'w', encoding='utf-8').write('\n'.join(c).strip('\n') + '\n')
    nsrc += len(chunks)
    # ---- extras chunks (blocks start with '## after=')
    ex = d + '/extras_tb.md'
    if os.path.exists(ex):
        txt = io.open(ex, encoding='utf-8-sig').read()
        blocks = [b for b in re.split(r'\n(?=## after=)', '\n' + txt) if b.strip()]
        cks = []; buf = []; size = 0
        for b in blocks:
            buf.append(b.strip('\n')); size += len(b.encode('utf-8'))
            if size > 26000: cks.append(buf); buf = []; size = 0
        if buf: cks.append(buf)
        for i, c in enumerate(cks, 1):
            io.open('en_in/X_%s_%02d.md' % (ch, i), 'w', encoding='utf-8').write('\n\n'.join(c) + '\n')
        nex += len(cks)
print('src chunks', nsrc, 'extras chunks', nex)
