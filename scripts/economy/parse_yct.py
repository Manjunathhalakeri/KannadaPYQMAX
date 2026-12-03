import re, json, io, sys
# usage: parse_yct.py <txt> <src> <out.jsonl>   (YCT format: "N." question, (a)-(d), exam tag line(s), "Ans. (x): explanation")
# anchor-based: every "Ans." line closes one question; the question start is the best "N." line between the previous Ans and this one.
txt, src, out = sys.argv[1:4]
t = io.open(txt, encoding='utf-8').read()
pages = re.split(r'=====PAGE (\d+)=====\n', t)
ZW = re.compile('[​‌‍﻿]')
HDR = re.compile(r'^(RRB Economics|YCT|Indian Economy|Indian Economy & Social Development|Economics|Economy|General Studies-6|ECONOMICS|Join @yct_hub.*|yct exam prep app)$', re.I)
lines = []
for i in range(1, len(pages), 2):
    pg = int(pages[i]); raw = [re.sub(r'\s+', ' ', ZW.sub('', x).replace('\xa0', ' ')).strip() for x in pages[i+1].split('\n')]
    raw = [x for x in raw if x]
    for k, x in enumerate(raw):
        if HDR.match(x): continue
        if k <= 3 and re.fullmatch(r'\d{1,3}', x): continue
        lines.append((pg, x))
m2 = []; k = 0
while k < len(lines):
    if re.fullmatch(r'Ans\.?\s*:?', lines[k][1]) and k + 1 < len(lines) and lines[k+1][1].startswith('('):
        m2.append((lines[k][0], 'Ans. ' + lines[k+1][1])); k += 2
    else: m2.append(lines[k]); k += 1
lines = m2
ANS = re.compile(r'^Ans\s*\.?\s*:?\s*\(?\s*([a-dA-D])\s*\)?\s*[:：\-–]?\s*(.*)$')
ANSANY = re.compile(r'^Ans\s*\.?\s*[:：]?\s*\(?\s*[a-dA-D]')
OPTA = re.compile(r'^\(a\)')
QNUM = re.compile(r'^(\d{1,3})\.\s*(.*)$')
TAGHINT = re.compile(r'(19|20)\d\d|Shift|PSC|SSC|RRB|UPSC|CDS|NDA|IAS|PCS|TET|Pre\b|Mains|Exam|Paper|Prelim|CAPF|CGL|CHSL|MTS|NTPC|Group|DSSSB|KVS|UGC|NET|Railway|Police|BPSC|MPSC|HPSC|UKPSC|RAS|Constable|Patwari|Stage|TGT|PGT', re.I)
def join(ls):
    s = ''
    for x in ls:
        if not s: s = x
        elif re.search(r'[A-Za-z]-$', s) and re.match(r'^[a-z]', x): s += x
        else: s += ' ' + x
    return re.sub(r'\s+', ' ', s).strip()
LIST = re.compile(r'^(\(?\d+[\.\)]|\([ivx]+\)|[IVX]+[\.\)]|[A-D][\.\)]|\([A-D]\)|Statement|Assertion|Reason|Select the|Codes?\b|List\s*-?\s*I|Choose|Consider|Match)')
def join_stem(ls):
    parts = []
    for x in ls:
        if parts and LIST.match(x): parts.append([x])
        elif not parts: parts.append([x])
        else: parts[-1].append(x)
    return '\n'.join(join(p) for p in parts)
anchors = [i for i, (pg, x) in enumerate(lines) if ANSANY.match(x) or ANS.match(x)]
recs = []; notes = []
prev_end = 0; prev_n = 0; prev_rec = None
for ai in anchors:
    # region (prev_end, ai): [explanation of previous | question]
    first_a = next((j for j in range(prev_end, ai) if OPTA.match(lines[j][1])), None)
    if first_a is None:
        notes.append(('noopt', lines[ai][0])); continue
    cands = []
    for j in range(prev_end, first_a):
        m = QNUM.match(lines[j][1])
        if m and not (m.group(2)[:1].isdigit() and not re.match(r'\d{1,2}\s*(?:st|nd|rd|th)\b', m.group(2))):
            cands.append((j, int(m.group(1)), m.group(2)))
    pick = None
    want = [c for c in cands if c[1] == prev_n + 1]
    if want: pick = want[-1] if len(want) > 1 and not want[0][2] and False else want[0]
    # a statement-list "1." can never be the pick for prev_n+1 unless prev_n==0, so the first match is the question number
    if pick is None:
        ones = [c for c in cands if c[1] == 1]
        if ones:
            pick = ones[0]
            if len(ones) > 1 and ones[0][2] and len(ones[0][2].split()) <= 9 and not re.search(r'[?:]$', ones[0][2]) and not ones[1][2][:1].isdigit() and ones[1][0] - ones[0][0] <= 2:
                pick = ones[1]      # first "1." is a chapter heading
    if pick is None and cands:
        pick = cands[-1] if len(cands) < 3 else cands[0]
        notes.append(('guess', lines[ai][0], pick[1], prev_n))
    if pick is None:
        notes.append(('nostart', lines[ai][0], prev_n)); prev_end = ai + 1; continue
    j0, n, rest = pick
    if prev_rec is not None and False: pass
    # explanation of the previous record = lines from prev_end to j0
    if recs and prev_end > 0:
        recs[-1]['expl'] = join(recs[-1]['_e'] + [x for _, x in lines[prev_end:j0]])
    ql = ([rest] if rest else []) + [x for _, x in lines[j0+1:ai]]
    k = next((j for j, x in enumerate(ql) if OPTA.match(x)), None)
    stem_l, opt_l = (ql[:k], ql[k:]) if k is not None else (ql, [])
    di = next((j for j, x in enumerate(opt_l) if re.search(r'\(d\)', x)), None)
    tag_l = []
    if di is not None:
        r_ = opt_l[di+1:]; j = 0
        while j < len(r_) and not TAGHINT.search(r_[j]): j += 1
        tag_l = r_[j:]; opt_l = opt_l[:di+1] + r_[:j]
    otext = join(opt_l); pos = []; start = 0
    for L in 'abcd':
        mm = re.compile(r'\(' + L + r'\)').search(otext, start)
        if not mm: break
        pos.append((L, mm.start(), mm.end())); start = mm.end()
    opts = []
    for jj, (L, s0, e0) in enumerate(pos):
        e1 = pos[jj+1][1] if jj + 1 < len(pos) else len(otext); opts.append(otext[e0:e1].strip())
    if len(opts) != 4: notes.append(('nopts%d' % len(opts), n, lines[ai][0]))
    ma = ANS.match(lines[ai][1])
    ans = ma.group(1).lower() if ma else '?'
    e0 = [ma.group(2)] if ma and ma.group(2) else []
    recs.append(dict(src=src, ref=str(n), page=lines[j0][0], tags='; '.join(tag_l), lang='en', stem=join_stem(stem_l), opts=opts, ans=ans, expl='', _e=e0))
    prev_end = ai + 1; prev_n = n
if recs: recs[-1]['expl'] = join(recs[-1]['_e'] + [x for _, x in lines[prev_end:prev_end + 30]])
for r in recs:
    r.pop('_e', None)
io.open(out, 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in recs))
print('anchors', len(anchors), 'records', len(recs), 'notes', len(notes), notes[:12])
