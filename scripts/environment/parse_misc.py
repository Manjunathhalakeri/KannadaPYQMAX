import re, json, io, sys
# generic parser for pw / pyq / dish / k21 (numbered MCQs, options (a)-(d) or (A)-(D))
def clean(t):
    t = t.replace('\r', '')
    t = t.replace('¿', 'fi').replace('À', 'fl').replace(' ', ' ')
    return t

def find_blocks(t, lower):
    """return list of (num, start, end) question blocks; end = start of next block"""
    A = '(a)' if lower else '(A)'
    D = '(d)' if lower else '(D)'
    qre = re.compile(r'(?m)^[ \t]*(\d{1,4})\.[ \t]*(?=\S|\n)')
    cands = [(int(m.group(1)), m.start(), m.end()) for m in qre.finditer(t)]
    blocks = []; pos = 0; n = 0; ci = 0
    while True:
        # candidates after pos
        after = [c for c in cands if c[1] >= pos]
        if not after: break
        strict = None; restart = None
        for c in after:
            if c[1] - pos > 12000 and blocks: break
            win = t[c[2]:c[2] + 1600]
            if A not in win: continue
            if c[0] in (n + 1, n + 2, n + 3) and c[1] - pos < 6000 and (strict is None or c[0] < strict[0]): strict = c
            if restart is None and c[0] == 1 and n > 0: restart = c
            if strict and strict[0] == n + 1: break
        pick = None
        if not blocks:
            pick = next((c for c in after if A in t[c[2]:c[2] + 1600]), None)
        else:
            if strict and strict[1] - pos < 6000: pick = strict
            elif restart: pick = restart
            elif strict: pick = strict
        if not pick: break
        n = pick[0]
        ia = t.find(A, pick[2])
        idd = t.find(D, ia)
        if ia < 0 or idd < 0: pos = pick[2]; continue
        blocks.append([pick[0], pick[1], None])
        pos = idd + 3
    for i in range(len(blocks)):
        blocks[i][2] = blocks[i + 1][1] if i + 1 < len(blocks) else len(t)
    return blocks

def split_opts(body, lower):
    L = 'abcde' if lower else 'ABCDE'
    # options markers (a) .. in order
    pos = 0; marks = []
    for ch in L[:4]:
        i = body.find('(%s)' % ch, pos)
        if i < 0: break
        marks.append((ch, i)); pos = i + 3
    if len(marks) < 4: return None
    stem = body[:marks[0][1]]
    opts = []
    for k, (ch, i) in enumerate(marks):
        j = marks[k + 1][1] if k + 1 < len(marks) else len(body)
        opts.append(body[i + 3:j])
    return stem, opts

TAGRX = re.compile(r'(19[5-9]\d|20[0-2]\d|\bPre\b|\bMains?\b|\bPSC\b|\bPCS\b|\bSSC\b|\bCDS\b|\bIAS\b|\bNDA\b|\bRRB\b|\bG\.S\.|Exam)')
def flat(s):
    s = re.sub(r'PSC Notes\s*General Science\s*\|\|\s*[A-Z]-\d+', ' ', s)
    s = re.sub(r'[A-Z]-\d+\s*\|\|\s*(Physics|Chemistry|Biology|General Science)', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def qdict(src, ref, subj, num, stem, opts, ans, expl, tags, page=0):
    return dict(src=src, ref='%s#%s' % (ref, num), page=page, tags=tags, lang='en', stem=stem, opts=opts, ans=ans, expl=expl, subj=subj)

def parse_inline(src, fn, lower=True, subj_rx=None):
    t = clean(open(fn, encoding='utf-8').read())
    # page header subject
    pages = re.split(r'=====PAGE (\d+)=====', t)
    # rebuild text with a subject marker per page
    parts = []; subj = ''
    pg_of = []
    for i in range(1, len(pages), 2):
        pno = int(pages[i]); body = pages[i + 1]
        if subj_rx:
            hm = re.match(r'\s*(' + subj_rx + r')\s*\n', body)
            if hm: subj = hm.group(1).strip()
        parts.append('\n\x01%d|%s\x02\n%s' % (pno, subj, body))
    t = ''.join(parts)
    blocks = find_blocks(t, lower)
    out = []
    for num, s, e in blocks:
        blk = t[s:e]
        pm = list(re.finditer(r'\x01(\d+)\|([^\x02]*)\x02', blk))
        # page/subject at block start: look back
        back = t[:s].rfind('\x01')
        mm = re.match(r'\x01(\d+)\|([^\x02]*)\x02', t[back:back + 80]) if back >= 0 else None
        page = int(mm.group(1)) if mm else 0; subj = mm.group(2) if mm else ''
        blk = re.sub(r'\x01\d+\|[^\x02]*\x02', '', blk)
        blk = re.sub(r'^[ \t]*\d{1,4}\.[ \t]*', '', blk, count=1)
        am = re.search(r'(?im)^[ \t]*Ans(?:wer)?\s*[.:]?\s*\(?([a-d])\)?\s*:?', blk)
        if not am: continue
        pre = blk[:am.start()]; expl = blk[am.end():]
        r = split_opts(pre, lower)
        if not r: continue
        stem, opts = r
        # tags: bracket [..] inside stem or lines after (d)
        tags = []
        for m in re.finditer(r'\[([^\]]{3,160})\]', stem): tags.append(flat(m.group(1)))
        stem = re.sub(r'\[[^\]]{3,160}\]', '', stem)
        od = opts[3].split('\n')
        keep = [od[0]]
        for ln in od[1:]:
            if ln.strip() == '': continue
            if TAGRX.search(ln) and len(ln) < 120: tags.append(flat(ln))
            else: keep.append(ln)
        opts[3] = ' '.join(keep)
        opts = [flat(o) for o in opts]
        stem = flat(stem)
        # numeric/statement stems keep newlines flattened
        expl = flat(expl)
        expl = re.sub(r'^(?:Hence|Exp(?:lanation)?\.?:?)\s*', '', expl)
        out.append(qdict(src, src, subj, num, stem, opts, am.group(1).upper(), expl, tags, page))
    return out

def parse_key_sections(src, fn, lower):
    """k21: sections of questions followed by 'Answer Sheet' + key n./(X)"""
    t = clean(open(fn, encoding='utf-8').read())
    t = re.sub(r'=====PAGE (\d+)=====\n', '\n', t)
    parts = re.split(r'(?m)^Answer Sheet\s*$', t)
    out = []
    # section i = questions text + (key of previous section at its head)
    keys = []
    qtexts = []
    kre = re.compile(r'(?m)^(\d{1,4})\.\s*\n\(([A-E])\)\s*$')
    for i, p in enumerate(parts):
        if i == 0: qtexts.append(p); continue
        ks = list(kre.finditer(p))
        # key block is the leading contiguous run
        end = 0; k = {}
        for m in ks:
            if m.start() - end > 6: break
            k[int(m.group(1))] = m.group(2); end = m.end()
        keys.append(k)
        qtexts.append(p[end:])
    for i, q in enumerate(qtexts):
        if i >= len(keys): break
        blocks = find_blocks(q, False)
        for num, s, e in blocks:
            blk = re.sub(r'^[ \t]*\d{1,4}\.[ \t]*', '', q[s:e], count=1)
            r = split_opts(blk, False)
            if not r: continue
            stem, opts = r
            tags = [flat(m.group(1)) for m in re.finditer(r'\[([^\]]{3,200})\]', stem)]
            stem = re.sub(r'\[[^\]]{3,200}\]', '', stem)
            ans = keys[i].get(num, '')
            if not ans: continue
            out.append(qdict(src, 'k21s%d' % i, '', num, flat(stem), [flat(o) for o in opts], ans, '', tags))
    return out

def parse_dish(fn):
    t = clean(open(fn, encoding='utf-8').read())
    t = re.sub(r'=====PAGE (\d+)=====\n', '\n', t)
    km = re.search(r'(?m)^1\.\n\(([a-d])\)\n14\.', t)
    ks = km.start()
    qtxt = t[:ks]
    rest = t[ks:]
    # key: runs of n.\n(x) pairs
    kre = re.compile(r'(?m)^(\d{1,4})\.\s*\n\(([a-d])\)\s*$')
    key = {}; end = 0
    em0 = re.search(r'(?m)^1\.[ \t]*\n?\(([a-d])\)[ \t]+[A-Za-z]', rest)
    kend = em0.start() if em0 else len(rest)
    for m in re.finditer(r'(\d{1,4})\.\s*\n?\(([a-d])\)', rest[:kend]):
        key.setdefault(int(m.group(1)), m.group(2))
    end = kend
    expl_txt = rest[end:]
    # explanations: "n. (x) text"
    ex = {}
    ere = re.compile(r'(?m)^[ \t]*(\d{1,4})\.\s*\(([a-d])\)\s*')
    em = list(ere.finditer(expl_txt))
    seq = []; exp = 1
    for m in em:
        if int(m.group(1)) == exp: seq.append(m); exp += 1
    for j, m in enumerate(seq):
        e = expl_txt[m.end(): seq[j + 1].start() if j + 1 < len(seq) else len(expl_txt)]
        ex[int(m.group(1))] = flat(e)
        key.setdefault(int(m.group(1)), m.group(2))
    out = []
    for num, s, e in find_blocks(qtxt, True):
        blk = re.sub(r'^[ \t]*\d{1,4}\.[ \t]*', '', qtxt[s:e], count=1)
        r = split_opts(blk, True)
        if not r: continue
        stem, opts = r
        ans = key.get(num, '')
        if not ans: continue
        out.append(qdict('dish', 'dish', '', num, flat(stem), [flat(o) for o in opts], ans.upper(), ex.get(num, ''), []))
    print('dish key', len(key), 'expl', len(ex))
    return out

def dump(name, rows):
    with io.open('raw_%s.jsonl' % name, 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(name, len(rows), 'with expl', sum(1 for r in rows if r['expl']), 'with tags', sum(1 for r in rows if r['tags']))

if __name__ == '__main__':
    which = sys.argv[1:] or ['pw', 'pyq', 'dish', 'k21']
    if 'pw' in which: dump('pw', parse_inline('pw', 'txt_pw.txt', True))
    if 'pyq' in which: dump('pyq', parse_inline('pyq', 'txt_pyq.txt', True, r'Physics|Chemistry|Biology|Botany|Zoology|General Science|Science and Technology|Science & Technology|Environment[^\n]*|Space[^\n]*|Computer[^\n]*'))
    if 'dish' in which: dump('dish', parse_dish('txt_dish.txt'))
    if 'k21' in which: dump('k21', parse_key_sections('k21', 'txt_k21.txt', False))


