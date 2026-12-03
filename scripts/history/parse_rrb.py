import re, json, sys, io
SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
t = open(SP + r'\txt_rrb.txt', encoding='utf-8').read()
pages = re.split(r'=====PAGE (\d+)=====', t)
MAXPAGE = 104

ZW = re.compile('[\u200b\u200c\u200d\ufeff]')

def clean_line(l):
    l = ZW.sub('', l)
    l = l.replace('\xa0', ' ')
    return l.strip()

# build list of (page, line)
lines = []
for i in range(1, len(pages), 2):
    pg = int(pages[i])
    if pg > MAXPAGE:
        break
    raw = [clean_line(x) for x in pages[i + 1].split('\n')]
    raw = [x for x in raw if x != '']
    # header: RRB History / number / YCT
    out = []
    for k, x in enumerate(raw):
        if x in ('RRB History', 'YCT') or x.startswith('Join @yct_hub') or x.lower() == 'yct exam prep app':
            continue
        if k <= 2 and re.fullmatch(r'\d{2,3}', x):
            continue
        out.append(x)
    for x in out:
        lines.append((pg, x))

# merge lone Ans.
m2 = []
k = 0
while k < len(lines):
    if lines[k][1] in ('Ans.', 'Ans') and k + 1 < len(lines) and lines[k+1][1].startswith('('):
        m2.append((lines[k][0], 'Ans. ' + lines[k+1][1])); k += 2
    else:
        m2.append(lines[k]); k += 1
lines = m2

PARTS = {'Medieval History': 'med', 'Modern History': 'mod', 'World History': 'wld', 'Ancient History': 'anc'}
EXAM_RE = re.compile(r'^RRB\b')
ANS_RE = re.compile(r'^Ans\s*\.?\s*:?\s*\(([a-dA-D*/&,\s]+)\)\s*[:：]?\s*(.*)$')
OPT_RE = re.compile(r'^\(a\)')

def has_a_ahead(idx, maxahead=40):
    for j in range(idx + 1, min(len(lines), idx + maxahead)):
        x = lines[j][1]
        if OPT_RE.match(x):
            return True
        if ANS_RE.match(x):
            return False
    return False

def second_same_before_a(idx, n):
    pat = re.compile(r'^%d\.(\s|$)' % n)
    for j in range(idx + 1, min(len(lines), idx + 40)):
        x = lines[j][1]
        if OPT_RE.match(x):
            return False
        if pat.match(x):
            return True
    return False

def heading_ahead(idx, e):
    pat = re.compile(r'^%d\.(\s|$)' % e)
    for j in range(idx + 1, min(len(lines), idx + 5)):
        if pat.match(lines[j][1]) and has_a_ahead(j):
            return True
    return False

def join_text(ls):
    s = ''
    for x in ls:
        if not s:
            s = x
        elif re.search(r'[A-Za-z]-$', s) and re.match(r'^[A-Za-z]', x):
            s += x
        else:
            s += ' ' + x
    return re.sub(r'\s+', ' ', s).strip()

def fix_noise(s):
    s = re.sub(r'(?<=\d)\s*\ufffd\s*(?=\d)', '-', s)
    s = s.replace('\ufffd', '')
    s = s.replace('\u2666', '')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

LISTITEM = re.compile(r'^(\(\d+\)|\d+[\.\)]|\([ivx]+\)|[IVX]+[\.\)]|[A-D][\.\)]|\([A-D]\)|[a-d]\)|Statement|Assertion|Reason|Select the|Codes?\b|List\s*-?\s*I|Choose the|Consider the|Match)')

def join_stem(ls):
    parts = []
    for x in ls:
        if parts and LISTITEM.match(x):
            parts.append([x])
        elif not parts:
            parts.append([x])
        else:
            parts[-1].append(x)
    return '\n'.join(fix_noise(join_text(p)) for p in parts)

recs = []
state = 'pre'
part = 'anc'
exp = 1
ch = 0
cur = None
notes = []
gaps = []
i = 0
# skip to 'Ancient History'
while lines[i][1] != 'Ancient History':
    i += 1
i += 1
state = 'heading'
exp = 1
ch = 0
first_in_part = True

def finish(cur):
    if cur is None:
        return
    qlines = cur['q']
    # split options
    k = None
    for j, x in enumerate(qlines):
        if OPT_RE.match(x):
            k = j
            break
    if k is None:
        notes.append(('noopts', cur['ref'], cur['page']))
        stem_l = qlines
        opt_l = []
    else:
        stem_l = qlines[:k]
        opt_l = qlines[k:]
    # tag lines: from first RRB line in opt_l (after options) on
    tag_l = []
    for j, x in enumerate(opt_l):
        if EXAM_RE.match(x):
            tag_l = opt_l[j:]
            opt_l = opt_l[:j]
            break
    otext = join_text(opt_l)
    # sequential scan for (a) (b) (c) (d)
    pos = []
    start = 0
    for L in 'abcd':
        mm = re.compile(r'\(' + L + r'\)').search(otext, start)
        if not mm:
            break
        pos.append((L, mm.start(), mm.end()))
        start = mm.end()
    opts = {}
    order = []
    for j, (L, s0, e0) in enumerate(pos):
        e1 = pos[j + 1][1] if j + 1 < len(pos) else len(otext)
        opts[L] = fix_noise(otext[e0:e1])
        order.append(L)
    if order != ['a', 'b', 'c', 'd'][:len(order)] or len(order) != 4:
        notes.append(('optorder', cur['ref'], cur['page'], order))
    optl = [opts[L] for L in order]
    tags = []
    for x in tag_l:
        if EXAM_RE.match(x):
            tags.append(re.sub(r'\)\s*[–-]\s*(?=\d)', ') ', fix_noise(x)))
        else:
            if tags:
                tags[-1] += ' ' + fix_noise(x)
                notes.append(('tagwrap', cur['ref'], cur['page'], x))
    rec = {
        'src': 'rrb', 'ref': cur['ref'], 'page': cur['page'],
        'tags': '; '.join(tags), 'lang': 'en',
        'stem': join_stem(stem_l), 'opts': optl,
        'ans': cur['ans'], 'expl': fix_noise(join_text(cur['e'])),
    }
    recs.append(rec)

qstate = None  # None / 'q' / 'e'
cur = None
while i < len(lines):
    pg, x = lines[i]
    if x in PARTS and x != 'Ancient History' and (qstate in ('e', None)):
        finish(cur); cur = None; qstate = None
        part = PARTS[x]; exp = 1; ch = 0; state = 'heading'; first_in_part = True
        i += 1
        continue
    m = re.match(r'^(\d+)\.(?:\s+(.*))?$', x)
    if m and qstate != 'q':
        n = int(m.group(1))
        rest = m.group(2) or ''
        # chapter heading?
        if state == 'heading' and first_in_part and n == 1 and second_same_before_a(i, 1):
            ch = 1; first_in_part = False
            i += 1
            continue
        if n >= exp and n <= exp + 3 and has_a_ahead(i) and not (state == 'heading' and first_in_part and n == 1 and second_same_before_a(i, 1)):
            finish(cur)
            if n != exp:
                gaps.append((part, exp, n, pg))
            cur = {'ref': '%s-%d' % (part, n), 'page': pg, 'q': [], 'e': [], 'ans': '?'}
            if rest:
                cur['q'].append(rest)
            qstate = 'q'
            exp = n + 1
            state = 'body'
            first_in_part = False
            i += 1
            continue
        if ch < n <= ch + 2 and n != exp and n <= 45 and qstate in ('e', None) and heading_ahead(i, exp):
            ch = n
            finish(cur); cur = None; qstate = None
            state = 'heading'
            i += 1
            continue
    if state == 'heading' and qstate is None:
        i += 1  # drop heading continuation lines
        continue
    if qstate == 'q':
        ma = ANS_RE.match(x)
        if ma:
            g = ma.group(1).lower()
            cur['ans'] = g if len(g) == 1 and g in 'abcd' else '?'
            if ma.group(2):
                cur['e'].append(ma.group(2))
            qstate = 'e'
        else:
            cur['q'].append(x)
    elif qstate == 'e':
        if state == 'heading':
            pass  # dropped heading continuation
        else:
            cur['e'].append(x)
    i += 1
finish(cur)

with io.open(SP + r'\raw\rrb.jsonl', 'w', encoding='utf-8') as f:
    for r in recs:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print('records', len(recs))
print('gaps', gaps)
print('notes', notes[:40], len(notes))

