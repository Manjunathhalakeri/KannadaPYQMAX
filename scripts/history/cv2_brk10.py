import json, sys, re
H = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist'
import glob
src = open(H + r'\b10src.txt', encoding='utf-8').read()
for fn in sorted(glob.glob(H + r'\b10_p*.txt')):
    src += '\n' + open(fn, encoding='utf-8').read()
src = src.replace('\u200c', '').replace('\u200d', '').replace('\u200b', '').replace('\ufeff', '')
recs = []; page = None; title = None; cur = None
def flush():
    global cur
    if cur:
        recs.append(cur)
    cur = None
for ln in src.splitlines():
    ln = ln.rstrip()
    if not ln.strip():
        continue
    if ln.startswith('#P '):
        flush(); page = int(ln[3:]); continue
    if ln.startswith('#T '):
        flush(); title = ln[3:].strip(); continue
    if ln.startswith('Q '):
        flush()
        n, tag, ans = [x.strip() for x in ln[2:].split('|')]
        cur = {"src": "brk", "ref": f"{title}-{n}", "page": page, "tags": tag, "lang": "kn",
               "stem": "", "opts": [], "ans": ans, "expl": ""}
        continue
    if ln.startswith('- '):
        cur['opts'].append(ln[2:].strip()); continue
    cur['stem'] = (cur['stem'] + '\n' + ln.strip()) if cur['stem'] else ln.strip()
flush()
with open(H + r'\brk10_new.jsonl', 'w', encoding='utf-8') as f:
    for r in recs:
        assert r['ans'] in 'abcd?' and len(r['ans']) == 1, r
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
bad = [(r['page'], r['ref'].rsplit('-', 1)[1], len(r['opts'])) for r in recs if len(r['opts']) != 4 or not r['stem']]
print(len(recs), 'records; ?:', sum(r['ans'] == '?' for r in recs), 'odd:', bad)
print('nums:', [r['ref'].rsplit('-', 1)[1] for r in recs])

