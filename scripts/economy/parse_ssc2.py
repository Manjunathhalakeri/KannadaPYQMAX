import re, json, io, bisect, sys
t = io.open('txt_ssc.txt', encoding='utf-8').read()
pages = re.split(r'=====PAGE (\d+)=====\n', t)
ZW = re.compile('[​‌‍﻿]')
text = ''; starts = []; pgs = []
for i in range(1, len(pages), 2):
    pg = int(pages[i])
    for l in pages[i+1].split('\n'):
        l = ZW.sub('', l).replace('\xa0', ' ').strip()
        if not l or l in ('Pinnacle', 'Economics') or re.fullmatch(r'\d{1,3}', l): continue
        if text and text.endswith('-') and len(text) > 1 and text[-2].isalpha() and l[:1].islower(): starts.append(len(text)); pgs.append(pg); text += l
        else:
            if text: text += ' '
            starts.append(len(text)); pgs.append(pg); text += l
def page_at(off):
    k = bisect.bisect_right(starts, off) - 1
    return pgs[max(k, 0)]
QM = list(re.finditer(r'(?<![\w.])Q\.\s*(\d+)\.?\s*', text))
SM = list(re.finditer(r'Sol\.\s*(\d+)\.?\s*\(([a-dA-D])\)\s*', text))
print(len(QM), len(SM))
solbynum = {}
for m in SM: solbynum.setdefault(int(m.group(1)), []).append(m)
recs = []; issues = []
for qi, m in enumerate(QM):
    n = int(m.group(1)); qend = QM[qi+1].start() if qi + 1 < len(QM) else len(text)
    sols = [s for s in solbynum.get(n, []) if m.end() <= s.start() < qend]
    if not sols: issues.append((n, 'nosol')); body = text[m.end():qend]; expl = ''; ans = '?'
    else:
        s = sols[0]; body = text[m.end():s.start()]; expl = text[s.end():qend].strip(); ans = s.group(2).lower()
    body = re.sub(r'\s+', ' ', body).strip()
    idx = [(x.start(), x.end()) for x in re.finditer(r'\(([a-d])\)\s*', body)]
    letters = [body[a+1] for a, _ in idx]
    best = None
    for i, (a, e) in enumerate(idx):
        if letters[i] == 'a':
            chain = [i]; need = 'b'
            for j in range(i+1, len(idx)):
                if letters[j] == need:
                    chain.append(j); need = chr(ord(need) + 1)
                    if need == 'e': break
            if len(chain) >= 2: best = chain
    if best:
        stem = body[:idx[best[0]][0]].strip(); opts = []
        for k, ci in enumerate(best):
            e = idx[ci][1]; en = idx[best[k+1]][0] if k + 1 < len(best) else len(body); opts.append(body[e:en].strip())
    else: stem = body; opts = []; issues.append((n, 'noopts'))
    if len(opts) != 4: issues.append((n, 'nopts=%d' % len(opts)))
    recs.append(dict(src='ssc', ref=str(n), page=page_at(m.start()), tags='SSC', lang='en', stem=stem, opts=opts, ans=ans, expl=re.sub(r'\s+', ' ', expl)))
io.open('raw_ssc.jsonl', 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in recs))
print(len(recs), issues[:20], len(issues))
