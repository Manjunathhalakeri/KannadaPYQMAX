import re, json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
raw = open(SP + r'\txt_cseA.txt', encoding='utf-8').read()
raw = re.sub(r'[\u200b\u200c\u200d\ufeff\x0c]', '', raw)
lines = []  # (page, text)
page = 0
pending_hdr = 0
for ln in raw.split('\n'):
    ln = ln.rstrip('\r')
    m = re.match(r'=====PAGE (\d+)=====', ln)
    if m:
        page = int(m.group(1)); pending_hdr = 3; continue
    if pending_hdr:
        s = ln.strip()
        if re.fullmatch(r'\d+', s) and pending_hdr == 3: pending_hdr = 2; continue
        if s == '' and pending_hdr in (3, 2): continue
        if s.startswith('https://t.me'): pending_hdr = 0; continue
        pending_hdr = 0
    if 'https://t.me' in ln: continue
    s = ln.strip()
    if s == '': continue
    lines.append((page, s))
N = len(lines)

# year headings, strictly in order of the contents list
years = [str(y) for y in range(1979, 2025) if y != 2007]
yi = -1
yrs = []
cur = ''
for i, (p, s) in enumerate(lines):
    if p >= 4 and yi + 1 < len(years) and s == years[yi + 1] and (i + 1 < N and re.match(r'^\d+\s*\.', lines[i + 1][1])):
        yi += 1; cur = s
    yrs.append(cur)

qre = re.compile(r'^(\d+)\s*\.\s*(.*)$')
ansre = re.compile(r'^Ans\s*[\.:,]\s*(.*)$|^Ans\s+(.*)$')
optA = [re.compile(r'^' + c + r'\s*[\.\)]\s*(.*)$') for c in 'ABCD']
optl = [re.compile(r'^' + c + r'\s*\)\s*(.*)$') for c in 'abcd']

def is_ans(s):
    return re.match(r'^Ans\s*[\.:,]', s) is not None

# locate question starts
starts = []  # (idx, num)
pos = 0
q = 1
missing = []
while q <= 300 and pos < N:
    found = None
    for k in range(pos, N):
        m = qre.match(lines[k][1])
        if m and int(m.group(1)) == q:
            # validate: an A. line within next 30 lines, before a line that starts the next number
            ok = False
            for j in range(k + 1, min(N, k + 30)):
                if optA[0].match(lines[j][1]): ok = True; break
                if is_ans(lines[j][1]): break
            if ok: found = k; break
    if found is None:
        missing.append(q); q += 1
        if q > 262: break
        continue
    starts.append((found, q))
    # next search position: after Ans line of this question
    pos = found + 1
    q += 1
print('starts', len(starts), 'missing', missing)

recs = []
for si, (k, qn) in enumerate(starts):
    end = starts[si + 1][0] if si + 1 < len(starts) else N
    # Ans line
    ansidx = None
    for j in range(k + 1, end):
        if is_ans(lines[j][1]): ansidx = j; break
    body_end = ansidx if ansidx is not None else end
    body = [lines[j][1] for j in range(k, body_end)]
    bpages = [lines[j][0] for j in range(k, body_end)]
    body[0] = qre.match(body[0]).group(2)
    # option detection
    opts = None; stem_lines = None
    # table type a) b) c) d)
    li = []
    last = -1
    for oi in range(4):
        found = None
        for j in range(last + 1, len(body)):
            if optl[oi].match(body[j]): found = j; break
        if found is None: li = None; break
        li.append(found); last = found
    if li:
        opts = []
        for oi in range(4):
            e = li[oi + 1] if oi < 3 else len(body)
            txt = [optl[oi].match(body[li[oi]]).group(1)] + body[li[oi] + 1:e]
            opts.append(' '.join(t for t in txt if t).strip())
        stem_lines = body[:li[0]]
        # drop header letters A B C D
        while stem_lines and stem_lines[-1] in ('A', 'B', 'C', 'D'): stem_lines.pop()
    else:
        # last ordered A-D block
        best = None
        for a0 in range(len(body)):
            if not optA[0].match(body[a0]): continue
            ps = [a0]; j = a0 + 1; ok = True
            for oi in (1, 2, 3):
                while j < len(body) and not optA[oi].match(body[j]): j += 1
                if j >= len(body): ok = False; break
                ps.append(j); j += 1
            if ok: best = ps
        if best:
            # prefer the LAST A block that is complete: recompute scanning for last A start with complete block
            opts = []
            for oi in range(4):
                e = best[oi + 1] if oi < 3 else len(body)
                txt = [optA[oi].match(body[best[oi]]).group(1)] + body[best[oi] + 1:e]
                opts.append(' '.join(t for t in txt if t).strip())
            stem_lines = body[:best[0]]
    if opts is None:
        recs.append(dict(qn=qn, err='noopts', body=body, k=k)); continue
    # fix stem: join lone "1." with next line
    st = []
    i = 0
    while i < len(stem_lines):
        s = stem_lines[i]
        if re.fullmatch(r'\d\.', s) and i + 1 < len(stem_lines):
            st.append(s + ' ' + stem_lines[i + 1]); i += 2; continue
        st.append(s); i += 1
    stem_lines = st
    stem = '\n'.join(stem_lines)
    tag_year = yrs[k]
    mb = re.search(r'\s*\[((?:19|20)\d\d)\]', stem)
    if mb:
        tag_year = mb.group(1) if not tag_year else tag_year
        stem = stem.replace(mb.group(0), '', 1)
    # answer
    ans = '?'
    if ansidx is not None:
        am = re.match(r'^Ans\s*[\.:,]\s*(.*)$', lines[ansidx][1]).group(1).strip()
        m2 = re.match(r'^\(?([A-Da-d])\)?\b\s*\*?\s*$|^\(?([A-Da-d])\)', am)
        if m2: ans = (m2.group(1) or m2.group(2)).lower()
        elif re.match(r'^[A-Da-d]\*$', am): ans = am[0].lower()
    # explanation
    expl = ''
    if ansidx is not None:
        nl = [lines[j][1] for j in range(ansidx + 1, end)]
        nl = [s for s in nl if s not in years]
        out = []
        for s in nl:
            if re.match(r'^(For More )?Refer\b', s, re.I): continue
            heading = (len(s) < 70 and not re.search(r'[\.,;:\)"\'\u201d\u2019]$', s) or (len(s) < 50 and s.endswith(')') and '.' not in s)) and s[0] not in '\uf0b7\uf0d8\uf0a7o-\u2022'
            if heading: break
            out.append(re.sub(r'^[\uf0b7\uf0d8\uf0a7\u2022\-]\s*|^o\s+', '', s))
            if sum(len(x) for x in out) > 900: break
        expl = re.sub(r'\s+', ' ', ' '.join(out)).strip()
        if len(expl) > 700:
            cut = expl[:700]
            kk = cut.rfind('. ')
            expl = cut[:kk + 1] if kk > 250 else cut.rstrip()
    stem = re.sub(r'\nOptions$', '', stem)
    stem = re.sub(r'\s*\[(?:19|20)\d\d(?:-[IVX]+)?\]', '', stem)
    if re.search(r'\(Q\.? ?\d+\)$', expl) and len(expl) < 80: expl = ''
    IMG = {
        191: "With reference to Buddhist history, tradition, and culture in India, consider the following pairs:\n1. Tabo monastery and temple complex : Spiti Valley\n2. Lhotsava Lhakhang temple, Nako : Zanskar Valley\n3. Alchii temple complex : Ladakh\nWhich of the pairs given above is/are correctly matched?",
        192: "With reference to the Indian history of art and culture, consider the following pairs:\nFamous work of Sculpture : Site\n1. A grand image of Buddha's Mahaparinirvana with numerous celestial musicians above and the sorrowful figures of his followers below : Ajanta\n2. A huge image of Varaha Avatar (boar incarnation) of Vishnu, as he rescues Goddess Earth from the deep and chaotic waters, sculpted on rock : Mount Abu\n3. “Arjuna’s Penance”/ “Descent of Ganga” sculpted on the surface of huge boulders : Mamallapuram\nWhich of the pairs given above is/are correctly matched?",
        202: "In the context of the history of India, consider the following pairs:\nTerm : Description\n(1) Eripatti : Land, revenue from which was set apart for the maintenance of the village tank\n(2) Taniyurs : Villages donated to a single Brahmin or a group of Brahmins\n(3) Ghatikas : Colleges generally attached to the temples\nWhich of the pairs given above is/are correctly matched?",
    }
    if qn in IMG: stem = IMG[qn]
    rec = {"src": "cseA", "ref": str(qn), "page": lines[k][0], "tags": ('CSE ' + tag_year) if tag_year else '',
           "lang": "en", "stem": stem, "opts": opts, "ans": ans, "expl": expl}
    recs.append(rec)

errs = [r for r in recs if 'err' in r]
good = [r for r in recs if 'err' not in r]
print('ok', len(good), 'errs', [(r['qn'], r['err']) for r in errs])
def fixq(s):
    return s.replace('„', '‘').replace('‟', '’').replace('―', '―')
for r in good:
    r['stem'] = fixq(r['stem']); r['opts'] = [fixq(o) for o in r['opts']]; r['expl'] = fixq(r['expl'])
    r['expl'] = re.sub(r'\s*\((?:Refer|refer) Q\.? ?\d+\)', '', r['expl'])
with open(SP + r'\raw\cseA.jsonl', 'w', encoding='utf-8') as f:
    for r in good:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('ans ?:', [(r['ref'], r['page']) for r in good if r['ans'] == '?'])
print('no Ans line:', [si for si in []])
