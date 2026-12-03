import re, json, io, sys
t = io.open('txt_rly.txt', encoding='utf-8').read()
t = re.sub(r'=====PAGE \d+=====\r?\n', '\n', t)
t = t.replace('\r', '')
# section split: question sections begin with "<Subject> - <Name> (total Q - n)" line
hdr = re.compile(r'(?m)^((?:Biology|Chemistry|Physics) - .+?) \(total Q - (\d+)\)\s*$')
sol = re.compile(r'(?m)^Solutions — (.+)$')
marks = []
for m in hdr.finditer(t):
    if m.start() < 2000: continue            # skip index
    marks.append((m.start(), 'Q', m.group(1)))
for m in sol.finditer(t): marks.append((m.start(), 'S', m.group(1).strip()))
marks.sort()
qre = re.compile(r'(?m)^(\d+)\)\s*')
out = []; stats = {}
secs = {}
for i, (pos, kind, name) in enumerate(marks):
    end = marks[i + 1][0] if i + 1 < len(marks) else len(t)
    chunk = t[pos:end]
    chunk = chunk.split('\n', 1)[1] if '\n' in chunk else ''
    secs.setdefault(name, {})
    secs[name][kind] = secs[name].get(kind, '') + '\n' + chunk
for name, d in secs.items():
    qs = {}
    body = d.get('Q', '')
    ms = list(qre.finditer(body))
    # keep only sequential numbers
    seq = []; exp = None
    for m in ms:
        v = int(m.group(1))
        if exp is None or v == exp: seq.append(m); exp = v + 1
    for j, m in enumerate(seq):
        blk = body[m.end(): seq[j + 1].start() if j + 1 < len(seq) else len(body)]
        am = re.search(r'(?m)^Ans: \(?([A-E])\)?\s*$', blk)
        if not am: continue
        pre = blk[:am.start()]
        om = list(re.finditer(r'(?m)^\(([A-E])\) ?', pre))
        if len(om) < 2: continue
        head = pre[:om[0].start()].strip()
        # source tag = last parenthesised line(s) of head
        lines = head.split('\n')
        k = len(lines)
        tag = ''
        for q in range(len(lines) - 1, -1, -1):
            if re.match(r'^\(.*\)$', lines[q].strip()) or (lines[q].strip().startswith('(') and q > 0 and ')' not in lines[q]):
                pass
        mt = re.search(r'\n\(((?:RRB|RPF|SSC|Group|ALP|NTPC|JE|Level|Tech|UP|DSSSB|Delhi|Bihar|CGL|CHSL|MTS)[^\n]*(?:\n[^\n]*)?)\)\s*$', '\n' + head)
        if mt:
            tag = re.sub(r'\s+', ' ', mt.group(1)).strip()
            stem = ('\n' + head)[:mt.start()].strip()
        else:
            stem = head
        stem = re.sub(r'\s*\n\s*', ' ', stem).strip()
        opts = []
        for q, o in enumerate(om):
            s = pre[o.end(): om[q + 1].start() if q + 1 < len(om) else len(pre)]
            opts.append(re.sub(r'\s*\n\s*', ' ', s).strip())
        qs[int(m.group(1))] = dict(stem=stem, tag=tag, opts=opts, ans=am.group(1))
    # solutions
    sb = d.get('S', '')
    sm = list(re.finditer(r'(?m)^Q(\d+)\. ', sb))
    sols = {}
    for j, m in enumerate(sm):
        blk = sb[m.end(): sm[j + 1].start() if j + 1 < len(sm) else len(sb)]
        e = re.search(r'Explanation:\s*(.*)', blk, re.S)
        ex = e.group(1) if e else ''
        ex = re.split(r'\n?Important [Oo]ne-?liners', ex)[0]
        ex = re.sub(r'\s*\n\s*', ' ', ex).strip()
        sols[int(m.group(1))] = ex
    n = 0
    for no, q in sorted(qs.items()):
        out.append(dict(src='rly', ref='%s#%d' % (name, no), page=0, tags=[q['tag']] if q['tag'] else [], lang='en',
                        stem=q['stem'], opts=q['opts'], ans=q['ans'], expl=sols.get(no, ''), subj=name))
        n += 1
    stats[name] = (n, len(sols))
with io.open('raw_rly.jsonl', 'w', encoding='utf-8') as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + '\n')
tot = 0
for k, v in stats.items(): print(k, v); tot += v[0]
print('TOTAL', tot, 'with expl', sum(1 for r in out if r['expl']))

