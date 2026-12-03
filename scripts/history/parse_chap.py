import re, json, sys, collections

SP = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
SRC = SP + r'\txt_chap.txt'
OUT = SP + r'\raw\chap.jsonl'
DEBUG = '--debug' in sys.argv

ZW = re.compile('[\u200b\u200c\u200d\u00ad\ufeff]')
t = open(SRC, encoding='utf8').read()
t = ZW.sub('', t)
parts = re.split(r'=====PAGE (\d+)=====', t)

SECTION = {'ANCIENT HISTORY', 'MEDIEVAL HISTORY', 'MODERN HISTORY', 'INDIAN HISTORY', 'ART & CULTURE',
           'ART AND CULTURE', 'WORLD HISTORY', 'ART, CULTURE AND CULTURAL TRADITIONS', 'ART, CULTURE AND', 'CULTURAL TRADITIONS', 'Objective GENERAL STUDIES', '14000+Q'}

HEADINGS = {'Religion and Philosophy', 'Art and Architecture', 'Sculpture and Paintings', 'Music and Dance', 'Folk Dance', 'Handicrafts and Martial Arts', 'Fairs and Festivals', 'Miscellaneous'}
# ---- 1. page cleaning -> stream of (page, line)
stream = []
for i in range(1, len(parts), 2):
    pn = int(parts[i])
    L = [l.strip() for l in parts[i + 1].split('\n')]
    L = [l for l in L if l]
    # page whose text layer puts a block (top-left column) after the answer key: move it to page start
    _ks = [j for j, l in enumerate(L) if re.match(r'^(?:\d+\.?\s*\([a-dA-D]\)\s*)+$', l)]
    if _ks and _ks[-1] + 1 < len(L) and L[_ks[-1] + 1] == 'Codes':
        L = L[_ks[-1] + 1:] + L[:_ks[-1] + 1]
    # remove footer lines
    keep = []
    for j, l in enumerate(L):
        if l in SECTION or l in HEADINGS:
            continue
        if l == str(pn):
            prev = L[j - 1] if j > 0 else ''
            nxt = L[j + 1] if j + 1 < len(L) else ''
            if prev in SECTION or nxt in SECTION:
                continue
        keep.append(l)
    for l in keep:
        stream.append((pn, l))

KEY_RE = re.compile(r'^(?:\d+\.?\s*\([a-dA-D]\)\s*)+$')
KEY_ITEM = re.compile(r'(\d+)\.?\s*\(([a-dA-D])\)')
QSTART = re.compile(r'^(\d+)\.\s*(.*)$')
TAG_RE = re.compile(r'\[[^\[\]]*\]')

# ---- 2. segment
questions = []   # dict(ch, num, page, lines)
keys = collections.defaultdict(dict)  # ch -> num -> letter
keygroup = 0
ch = 0
cur = None
def chapter_header(k, curlines):
    """stream index k is a '1. ' line; return number of trailing lines of curlines that form a chapter header (or 0)"""
    # look back through curlines (they hold the lines since the last question start)
    exp = str(ch + 1)
    tl = curlines
    if tl and tl[-1] == 'Language and Literature' and ch + 1 == 29:
        return 1
    for back in range(2, 5):
        if len(tl) >= back and tl[-back] == exp:
            titles = tl[-back + 1:]
            if all(not re.match(r'^(\([a-dA-D1-5]\)|\d+[\.\s]|\d+$|\[)', x) for x in titles):
                return back
    return 0

for k, (pn, l) in enumerate(stream):
    if KEY_RE.match(l):
        for n, a in KEY_ITEM.findall(l):
            n = int(n)
            if n == 1:
                keygroup += 1
            keys[keygroup][n] = a.lower()
        continue
    m = QSTART.match(l)
    if m:
        n = int(m.group(1))
        done = cur is None or sum(len(re.findall(r'\([a-e]\)', x)) for x in cur['lines']) >= 4
        hb = 0
        if n == 1 and cur is not None and done:
            hb = chapter_header(k, cur['lines'])
        if n == 1 and (cur is None or hb):
            if hb:
                del cur['lines'][-hb:]
            ch += 1
            cur = dict(ch=ch, num=1, page=pn, lines=[m.group(2)], tail_after_d=None)
            questions.append(cur)
            continue
        if cur is not None and cur['ch'] == ch and ((n == cur['num'] + 1 and done) or (n >= 7 and cur['num'] < n <= cur['num'] + 60)):
            cur = dict(ch=ch, num=n, page=pn, lines=[m.group(2)])
            questions.append(cur)
            continue
    if cur is not None:
        cur['lines'].append(l)

# ---- 3. build records
STRUCT = re.compile(r'^(?:(?:I{1,3}|IV|V|VI)\.\s|\d{1,2}\.\s|[A-F]\.\s|List|Codes|A B C D|Select|Which of the|Choose|Assertion|Reason|Statement|Code|Codes:|Consider the following)')

def smart_join(lines, structural=True):
    out = ''
    for k, l in enumerate(lines):
        if k == 0:
            out = l
            continue
        if structural and STRUCT.match(l):
            out += '\n' + l
        elif re.search(r'[A-Za-z]-$', out) and re.match(r'^[A-Za-z]', l) and not out.endswith(' -'):
            out += l
        else:
            out += ' ' + l
    return out

def clean(s):
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' *\n *', '\n', s)
    return s.strip()

def parse_opts(opt_lines):
    if not opt_lines:
        return []
    # join lines, remembering which markers start a line
    out = ''
    for k, l in enumerate(opt_lines):
        starts = re.match(r'^\([a-e]\)', l) is not None
        if k == 0:
            out = ('\x02' if starts else '') + l
        elif starts:
            out += ' \x02' + l
        elif re.search(r'[A-Za-z]-$', out) and re.match(r'^[A-Za-z]', l):
            out += l
        else:
            out += ' ' + l
    out = re.sub(r'[ \t]+', ' ', out)
    res = []
    idx = 0
    found = []
    letters = 'abcde'
    for L in letters:
        m = None
        for pat in (r'\x02\(%s\)' % L, r'\(%s\)' % L, r'(?<=\s)%s\)' % L, r'\(%s(?=\s)' % L):
            m = re.compile(pat).search(out, idx)
            if m:
                break
        if not m and found and L in 'bcd':
            # duplicated previous label (source typo): reuse previous letter marker
            m = re.compile(r'\x02\([a-d]\)').search(out, idx) or re.compile(r'\([a-d]\)').search(out, idx)
        if not m:
            break
        s = m.start()
        e = m.end()
        if out[s] == '\x02':
            s += 1
        found.append((s, e))
        idx = e
        if L == 'd':
            # (e) only if line-start marker
            m2 = re.compile(r'\x02\(e\)').search(out, idx)
            if m2:
                found.append((m2.start() + 1, m2.end()))
            break
    for k, (s, e) in enumerate(found):
        nxt = found[k + 1][0] if k + 1 < len(found) else len(out)
        seg = out[e:nxt].replace('\x02', '').strip()
        # the segment for each option starts after the marker; strip the marker itself
        res.append(seg)
    return res

recs = []
tails = []
for q in questions:
    lines = q['lines']
    lines = q['lines']
    # tags: [..] anywhere in the question block (may span lines)
    S = '\x01'.join(lines)
    tags = [tg for tg in TAG_RE.findall(S.replace('\x01', ' ')) if re.search(r'[A-Za-z]{2}', tg)]
    for tg in tags:
        pat = re.escape(tg).replace(r'\ ', r'[ \x01]+')
        S = re.sub(pat, '', S, count=1)
    # malformed tags (missing bracket): '[IAS (Pre) 2004' or '[BPSC 2019)'
    for mm in re.finditer(r'\[[^\[\]\x01]*?(?:19|20)\d\d\)?', S.replace('\x01', ' ')):
        tg = mm.group(0)
        pat = re.escape(tg).replace(r'\ ', r'[ \x01]+')
        S, nsub = re.subn(pat + r'\]?', '', S, count=1)
        if nsub:
            tags.append(tg.rstrip(')') + ']')
    lines = [x.strip() for x in S.split('\x01')]
    lines = [x for x in lines if x]
    ia = None
    for j, l in enumerate(lines):
        if re.match(r'^\(a\)', l):
            ia = j
            break
    if ia is None:
        stem_lines, opt_lines = lines, []
    else:
        stem_lines, opt_lines = lines[:ia], lines[ia:]
    dd = []
    for x in stem_lines:
        if dd and x == dd[-1] and x == 'A B C D':
            continue
        dd.append(x)
    stem = clean(smart_join(dd))
    opts = parse_opts(opt_lines)
    ans = keys.get(q['ch'], {}).get(q['num'], '?')
    recs.append(dict(src='chap', ref='%d.%d' % (q['ch'], q['num']), page=q['page'],
                     tags='; '.join(x[1:-1].strip() for x in tags), lang='en', stem=stem, opts=opts,
                     ans=ans, expl='', _ch=q['ch'], _n=q['num'], _optlines=opt_lines))
if DEBUG:
    # tails of last option
    for r in recs:
        ol = r['_optlines']
        jd = None
        for j, l in enumerate(ol):
            if re.search(r'\(d\)', l):
                jd = j
        if jd is not None and len(ol) - jd > 1:
            print(r['ref'], r['page'], ol[jd:])
    sys.exit()

with open(OUT, 'w', encoding='utf8') as f:
    for r in recs:
        r = {k: v for k, v in r.items() if not k.startswith('_')}
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(recs), 'chapters', ch, 'keygroups', keygroup)

_qn = collections.defaultdict(set)
for r in recs:
    _qn[r['_ch']].add(r['_n'])
for c in sorted(keys):
    ex = sorted(set(keys[c]) - _qn[c])
    if ex:
        print('extra keys ch', c, ex[:20])

