import re, json, io, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
SP = re.compile(r'[À-ÖØ-öø-ÿŒœŠšŸŽžƒˆ˜™›]')
PG = re.compile(r'=====PAGE (\d+)=====')

def dump(name, rows):
    with io.open("raw_%s.jsonl" % name, "w", encoding="utf-8") as f:
        for i, r in enumerate(rows, 1):
            r.update({"src": name, "ref": "%s#%d" % (name, i), "lang": "en"})
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ---------------- Selection ----------------
def parse_sel():
    t = io.open("txt_sel.txt", encoding="utf-8").read()
    pages = [(int(m.group(1)), m.start()) for m in PG.finditer(t)]
    def page_of(pos):
        p = 0
        for n, s in pages:
            if s <= pos: p = n
            else: break
        return p
    bounds = [(0, 'x'), (3, '01'), (57, '02'), (138, '03'), (207, '04'), (278, '05'), (413, '06'), (672, '07'), (956, '08'), (1010, '09'), (1207, '10')]
    def topic(pg):
        c = 'x'
        for b, k in bounds:
            if pg >= b: c = k
        return c
    ms = list(re.finditer(r'(?m)^Q\.(\d+)\s*$', t))
    rows = []; bad = 0
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        blk = t[m.end():end]
        blk = re.sub(r'=====PAGE \d+=====\n\s*\d*\s*\n?', '', blk)
        blk = re.split(r'(?m)^TOPIC \d+\s*$', blk)[0]
        blk = blk.strip('\n')
        lines = blk.split('\n')
        tag = lines[0].strip() if lines else ''
        body = '\n'.join(lines[1:])
        ca = re.search(r'(?m)^Correct Answer:\s*\(([a-dA-D])\)', body)
        a = re.search(r'(?m)^\(a\)\s*$', body)
        if not ca or not a: bad += 1; continue
        stem = re.sub(r'\s+', ' ', body[:a.start()]).strip()
        oblock = body[a.start():ca.start()]
        parts = re.split(r'(?m)^\(([a-e])\)\s*$', oblock)
        opts = []
        for j in range(1, len(parts), 2):
            tx = parts[j + 1].replace('✔', '')
            opts.append(re.sub(r'\s+', ' ', tx).strip())
        ex = body[ca.end():]
        em = re.search(r'Explanation:\s*(.*?)(?=\nExam One-Liners:|\Z)', ex, re.S)
        expl = re.sub(r'\s+', ' ', em.group(1)).strip() if em else ''
        ol = re.search(r'Exam One-Liners:\s*(.*)', ex, re.S)
        rows.append({"page": page_of(m.start()), "tags": [tag] if tag else [], "stem": stem, "opts": opts, "ans": ca.group(1).upper(), "expl": expl, "subj": "SEL" + topic(page_of(m.start()))})
    print("sel", len(ms), "parsed", len(rows), "bad", bad)
    dump("sel", rows)

# ---------------- bilingual YCT (Hindi legacy font garble) ----------------
VOC = None
def vocab():
    global VOC
    if VOC is None:
        VOC = set()
        for fn in ("raw_comp.jsonl", "raw_sel.jsonl"):
            for l in io.open(fn, encoding="utf-8"):
                r = json.loads(l)
                for tx in [r["stem"]] + r["opts"]:
                    VOC.update(w.lower() for w in re.findall(r"[A-Za-z]{2,}", tx))
    return VOC
def english_tail(tail):
    ws = re.findall(r"[A-Za-z]{2,}", tail)
    if not ws: return True
    v = vocab()
    return sum(1 for w in ws if w.lower() in v) >= 0.7 * len(ws)
def clean_piece(s):
    m = SP.search(s)
    if m:
        i = s.rfind('/', 0, m.start())
        s = s[:i] if i >= 0 else ''
    # cut a trailing slash-tail that is not English (Hindi transliteration without special glyphs)
    for mm in re.finditer(r'/', s):
        tail = s[mm.end():]
        if re.search(r'[A-Za-z]{3,}', tail) and not english_tail(tail) or re.search(r'[\[\]^{}&]', tail):
            return s[:mm.start()]
    return s
def clean_line(line):
    if '/' not in line and not SP.search(line): return line
    pieces = re.split(r'(?=\([a-d]\)\s)', line)
    out = []
    for p in pieces:
        out.append(clean_piece(p))
    return ' '.join(x for x in out if x.strip())

def parse_bi(name, fn, with_expl=False):
    t = io.open(fn, encoding="utf-8").read()
    ptxt = re.split(r'=====PAGE (\d+)=====\n', t)
    lines = []
    for k in range(1, len(ptxt), 2):
        pg = int(ptxt[k]); L = ptxt[k + 1].split('\n')
        title = ''
        for j in range(min(8, len(L))):
            if re.match(r'^\s*YCT\s*$', L[j]):
                title = next((x.strip() for x in L[:j] if x.strip() and not re.match(r'^\s*\d+\s*$', x)), '')
                L = L[j + 1:]; break
        for x in L:
            lines.append((pg, title, x.replace('\t', ' ').rstrip()))
    n = len(lines); i = 0; last = None; blocks = []
    def is_start(idx, num):
        for q in range(idx, min(idx + 9, n)):
            if re.search(r'\(a\)', lines[q][2]): return True
            if q > idx and re.match(r'^\s*\d{1,4}\s*\.\s+\S', lines[q][2]): return False
        return False
    cur = None
    for idx, (pg, title, x) in enumerate(lines):
        if re.search(r'Telegram|apna_|@yct|Click Here|Grid Hosting', x): continue
        m = re.match(r'^\s*(\d{1,4})\s*\.\s+(.*)$', x)
        if m and (cur is None or any(re.match(r'^\s*Ans', l) for l in cur['lines'])) and is_start(idx, int(m.group(1))):
            cur = {"num": int(m.group(1)), "page": pg, "subj": title, "lines": [m.group(2)]}
            blocks.append(cur); continue
        if cur is not None: cur['lines'].append(x)
    rows = []; skip = collections.Counter()
    for b in blocks:
        L = b['lines']
        ai = next((q for q, l in enumerate(L) if re.match(r'^\s*Ans\b', l)), None)
        if ai is None: skip['noans'] += 1; continue
        am = re.match(r'^\s*Ans\W*\(?\s*([a-dA-D])\s*\)?', L[ai])
        if not am: skip['ansfmt'] += 1; continue
        pre = [clean_line(l) for l in L[:ai]]
        ex = ''
        if with_expl:
            ex = re.sub(r'\s+', ' ', re.sub(r'^\s*Ans\W*\(?\s*[a-dA-D]\s*\)?\s*[:.]?', '', ' '.join(L[ai:]), count=1)).strip()
        txt = '\n'.join(pre)
        pos = []; cp = 0
        for ch in 'abcd':
            mm = re.search(r'\(%s\)' % ch, txt[cp:])
            if not mm: pos = None; break
            pos.append(cp + mm.start()); cp = cp + mm.end()
        if pos is None: skip['noopts'] += 1; continue
        stem = re.sub(r'\s+', ' ', txt[:pos[0]]).strip()
        opts = []
        for q in range(4):
            e = pos[q + 1] if q < 3 else len(txt)
            opts.append(re.sub(r'\s+', ' ', txt[pos[q] + 3:e]).strip())
        # tag = trailing non-option lines after the last option (take lines of the last piece after first newline)
        lastp = txt[pos[3] + 3:]
        tl = [re.sub(r'\s+', ' ', z).strip() for z in lastp.split('\n')[1:]]
        tl = [z for z in tl if z and re.search(r'\d{4}|Shift|SHIFT|\d{2}\.\d{2}|Exam|Paper|PGT|TGT|PRT|Principal|JE|Asst|Operator|Constable', z)]
        tag = '; '.join(tl[-2:]) if tl else ''
        if tag: opts[3] = re.sub(r'\s+', ' ', lastp.split('\n')[0]).strip()
        if len(re.findall(r'[A-Za-z]{3,}', stem)) < 3: skip['hindi_stem'] += 1; continue
        if any(not o for o in opts): skip['emptyopt'] += 1; continue
        rows.append({"page": b['page'], "tags": [tag] if tag else [], "stem": stem, "opts": opts, "ans": am.group(1).upper(), "expl": ex, "subj": b['subj']})
    print(name, "blocks", len(blocks), "parsed", len(rows), dict(skip))
    dump(name, rows)

if __name__ == "__main__":
    w = sys.argv[1:] or ["sel", "cmp", "kvs"]
    if "sel" in w: parse_sel()
    if "cmp" in w: parse_bi("cmp", "txt_cmp.txt")
    if "kvs" in w: parse_bi("kvs", "txt_kvs.txt")
    for k in ("o3016", "o2997"):
        if k in w: parse_bi(k, "txt_%s_c.txt" % k, True)
