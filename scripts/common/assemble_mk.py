import re, glob, os, shutil, collections
D = "parts17mk"
def read_map(pattern, n_fields):
    out = collections.OrderedDict(); bad = []
    for f in sorted(glob.glob(os.path.join(D, pattern))):
        for ln in open(f, encoding="utf-8-sig").read().splitlines():
            if not ln.strip(): continue
            parts = ln.split("|", n_fields - 1)
            if len(parts) < n_fields: bad.append((os.path.basename(f), ln[:60])); continue
            out.setdefault(parts[0].strip(), []).append([p.strip() for p in parts[1:]])
    return out, bad
tips, bad1 = read_map("tipskn_*.txt", 2)
bold, bad2 = read_map("boldkn_*.txt", 2)
fix, bad3 = read_map("fixkn_*.txt", 3)
# English T lines for label check
en_t = {}
for f in glob.glob("parts17m/src_*.txt"):
    cur = None
    for ln in open(f, encoding="utf-8-sig").read().split("\n"):
        m = re.match(r"^=== (\S+) \| ", ln)
        if m: cur = m.group(1)
        elif ln.startswith("T: "): en_t[cur] = ln[3:]
labs = lambda s: re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*", s)
stats = collections.Counter(); notes = []
KN = r"ಀ-೿‌‍"
PLURAL = ["ಹೊರಗುಳಿಯುತ್ತವೆ", "ಹೊರಬೀಳುತ್ತವೆ", "ಹೊರಹೋಗುತ್ತವೆ", "ಬಿದ್ದುಹೋಗುತ್ತವೆ"]
SINGULAR = ["ಹೊರಗುಳಿಯುತ್ತದೆ", "ಹೊರಬೀಳುತ್ತದೆ", "ಹೊರಹೋಗುತ್ತದೆ", "ಬಿದ್ದುಹೋಗುತ್ತದೆ"]
def elim_words(seg):
    for w in PLURAL:
        seg, n = re.subn(rf"(?<![{KN}]){w}(?![{KN}])", "eliminate ಆಗುತ್ತವೆ", seg); stats["elim_word"] += n
    for w in SINGULAR:
        seg, n = re.subn(rf"(?<![{KN}]){w}(?![{KN}])", "eliminate ಆಗುತ್ತದೆ", seg); stats["elim_word"] += n
    return seg
def clean(t):
    t = t.replace(chr(0x2014), ", ").replace(chr(0x2013), "-")
    t = re.sub(r"\(([A-D])\)", lambda m: "(" + m.group(1).lower() + ")", t)
    parts = t.split(" || ")
    parts = [elim_words(p) if p.strip().startswith("**Elimination:**") else p for p in parts]
    return " || ".join(parts)
for src in sorted(glob.glob("parts17kb/src_*.txt")):
    text = open(src, encoding="utf-8-sig").read()
    blocks = re.split(r"(?m)^(?==== )", text); out = []
    for b in blocks:
        m = re.match(r"=== (\S+) \| ", b)
        if not m: out.append(b); continue
        i = m.group(1); lines = b.rstrip("\n").split("\n"); new = []; e_no = 0; placed = False
        tip = None
        if i in en_t:
            if i in tips:
                tip = clean(tips[i][0][0])
                if labs(tip) != labs(en_t[i]): notes.append(f"LABEL MISMATCH {i}: {labs(tip)} vs {labs(en_t[i])}"); stats["label_mismatch"] += 1
            else: notes.append(f"NO KANNADA TIP {i}"); stats["tip_missing"] += 1
        phrases = [p.strip() for row in bold.get(i, []) for p in row[0].split(";;") if p.strip()][:4]
        fixes = {int(r[0]): r[1] for r in fix.get(i, []) if r[0].isdigit()}
        def put_tip():
            if tip: new.append("T: " + tip); stats["tips"] += 1
        for ln in lines:
            if ln.startswith("I: "): stats["I_dropped"] += 1; continue
            if ln.startswith("T: "):
                if not placed: put_tip(); placed = True
                continue
            if ln.startswith("S: ") and not placed: put_tip(); placed = True
            if ln.startswith("E: "):
                e_no += 1
                if e_no in fixes: ln = "E: " + fixes[e_no]; stats["E_fixed"] += 1
                for p in list(phrases):
                    if "**" in p or len(p) < 4: phrases.remove(p); stats["bold_skipped"] += 1; continue
                    pos = ln.find(p)
                    if pos < 0: continue
                    seg_before = ln[:pos]
                    if seg_before.count("**") % 2 == 1 or "**" in ln[pos:pos + len(p)]: phrases.remove(p); stats["bold_skipped"] += 1; continue
                    if p.count("(") != p.count(")"): phrases.remove(p); stats["bold_skipped"] += 1; continue
                    ln = ln[:pos] + "**" + p + "**" + ln[pos + len(p):]; phrases.remove(p); stats["bolded"] += 1
            new.append(ln)
        if not placed: put_tip()
        for p in phrases: stats["bold_not_found"] += 1; notes.append(f"bold not found {i}: {p[:50]}")
        out.append("\n".join(new) + "\n\n")
        stats["entries"] += 1
    open(os.path.join(D, os.path.basename(src)), "w", encoding="utf-8").write("".join(out))
shutil.copy("parts17kb/tables.md", os.path.join(D, "tables.md"))
shutil.copy("parts17kb/meta.txt", os.path.join(D, "meta.txt"))
print(dict(stats)); print("unparsed lines:", len(bad1), len(bad2), len(bad3))
open("assemble_mk_notes.txt", "w", encoding="utf-8").write("\n".join(notes))
print("notes", len(notes), "(see assemble_mk_notes.txt); english tips", len(en_t))
