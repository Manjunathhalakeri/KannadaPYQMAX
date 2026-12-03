import re, json, io
# UPSC/all-state chapterwise book: "N. question  [exam tags]  (a) ..(d)" with NO answer key; numbering restarts per chapter
t = io.open('txt_upsc.txt', encoding='utf-8').read()
pages = re.split(r'=====PAGE (\d+)=====\n', t)
ZW = re.compile('[​‌‍﻿]')
lines = []
for i in range(1, len(pages), 2):
    pg = int(pages[i])
    raw = [re.sub(r'\s+', ' ', ZW.sub('', x).replace('\xa0', ' ')).strip() for x in pages[i+1].split('\n')]
    raw = [x for x in raw if x]
    for k, x in enumerate(raw):
        if k <= 2 and (re.fullmatch(r'\d{1,3}', x) or x.isupper() and len(x) < 40): continue
        lines.append((pg, x))
QNUM = re.compile(r'^(\d{1,3})\.\s+(.*)$|^(\d{1,3})\.$')
chap = ''; recs = []; cur = None; exp = 1; notes = []
def has_d(c): return any(re.search(r'\(d\)', x) for x in c['l'])
def join(ls):
    s = ''
    for x in ls:
        if not s: s = x
        elif re.search(r'[A-Za-z]-$', s) and re.match(r'^[a-z]', x): s += x
        else: s += ' ' + x
    return re.sub(r'\s+', ' ', s).strip()
LIST = re.compile(r'^(\(?\d+[\.\)]|\([ivx]+\)|[IVX]+[\.\)]|[A-D][\.\)]|\([A-D]\)|Statement|Assertion|Reason|Select the|Codes?\b|List\s*-?\s*I|Choose|Consider|Match|I\.|II\.|III\.|IV\.)')
def join_stem(ls):
    parts = []
    for x in ls:
        if parts and LIST.match(x): parts.append([x])
        elif not parts: parts.append([x])
        else: parts[-1].append(x)
    return '\n'.join(join(p) for p in parts)
def finish():
    global cur
    if not cur: return
    l = cur['l']; k = next((j for j, x in enumerate(l) if re.match(r'^\(a\)', x)), None)
    if k is None: notes.append(('noopt', cur['ref'], cur['page'])); cur = None; return
    stem_l = l[:k]; opt_l = l[k:]
    otext = join(opt_l); pos = []; start = 0
    for L in 'abcd':
        mm = re.compile(r'\(' + L + r'\)').search(otext, start)
        if not mm: break
        pos.append((L, mm.start(), mm.end())); start = mm.end()
    opts = []
    for j, (L, s0, e0) in enumerate(pos):
        e1 = pos[j+1][1] if j + 1 < len(pos) else len(otext); opts.append(otext[e0:e1].strip())
    if len(opts) == 4 and len(opts[3]) > 130: opts[3] = opts[3][:130].rsplit(' ', 1)[0]
    stem = join_stem(stem_l); tags = []
    for m in re.finditer(r'\[([^\]]{3,120})\]', stem): tags.append(m.group(1).strip())
    stem = re.sub(r'\s*\[[^\]]{3,120}\]', '', stem).strip()
    if len(opts) != 4: notes.append(('nopts%d' % len(opts), cur['ref'], cur['page']))
    recs.append(dict(src='upsc', ref='%d-%s' % (cur['cid'], cur['ref']), page=cur['page'], chap=cur['chap'], tags='; '.join(tags), lang='en', stem=stem, opts=opts, ans='?', expl='', _k=(cur['cid'], int(cur['ref']))))
    cur = None
KEYLINE = re.compile(r'^(?:\d{1,3}\.\s*\(?[a-dA-D]\)?\s*)+$')
keys = {}; chapid = 0
for pg, x in lines:
    if x in ('Objective GENERAL STUDIES', '14000+Q') or x.startswith('Join '): continue
    if KEYLINE.match(x):
        for a, b in re.findall(r'(\d{1,3})\.\s*\(?([a-dA-D])\)?', x): keys[(chapid, int(a))] = b.lower()
        continue
    m = QNUM.match(x)
    if m:
        n = int(m.group(1) or m.group(3)); rest = m.group(2) or ''
        ok = (cur is None and (n == 1 or exp <= n < exp + 6)) or (cur is not None and has_d(cur) and (exp <= n < exp + 6 or n == 1) and bool(rest) )
        if ok:
            finish()
            if n == 1 and exp > 2: chapid += 1
            exp = n + 1
            cur = dict(ref=str(n), page=pg, l=[rest] if rest else [], chap=chap, cid=chapid); continue
    if cur is not None: cur['l'].append(x)
finish()
for r in recs: r['ans'] = keys.get(r.pop('_k'), '?')
print('keys', len(keys), 'ans?', sum(1 for r in recs if r['ans'] == '?'))
io.open('raw_upsc.jsonl', 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in recs))
import collections
print(len(recs), collections.Counter(len(r['opts']) for r in recs), 'notes', len(notes), notes[:10], 'notags', sum(1 for r in recs if not r['tags']))
