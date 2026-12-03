import re, glob, os, sys
SP = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
stems = ["91_f", "91_g", "91_h", "91_i", "92_a"]
tags = ["**Mnemonic:**", "**Elimination:**", "**Special point:**"]
bad = 0
tot = 0
for s in stems:
    src = open(os.path.join(SP, "m13", f"src_{s}.txt"), encoding="utf-8").read().replace("\r\n", "\n").split("\n")
    files = sorted(glob.glob(os.path.join(SP, "k13", f"src_{s}_[0-9][0-9].txt")))
    kn = []
    for f in files:
        kn += open(f, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
    def stat(lines):
        return dict(hdr=sum(l.startswith("=== ") for l in lines), ans=sum(l.startswith("ANS: ") for l in lines),
                    opt=sum(bool(re.match(r"\([A-D]\) ", l)) for l in lines), E=sum(l.startswith("E: ") for l in lines),
                    T=sum(l.startswith("T: ") for l in lines), S=sum(l.startswith("S: ") for l in lines),
                    head=sum(l.startswith("#") for l in lines))
    a, b = stat(src), stat(kn)
    print(s, len(files), a == b, a if a != b else "", b if a != b else "")
    if a != b: bad += 1
    tot += a["hdr"]
    # headers identical
    sh = [l for l in src if l.startswith("=== ")]; kh = [l for l in kn if l.startswith("=== ")]
    if sh != kh: print("  header mismatch"); bad += 1
    # ANS vs option
    opts = {}
    for i, l in enumerate(kn):
        m = re.match(r"\(([A-D])\) (.*)", l)
        if m: opts[m.group(1)] = m.group(2)
        if l.startswith("=== "): opts = {}
        m = re.match(r"ANS: \(([A-D])\) (.*)", l)
        if m and opts.get(m.group(1)) != m.group(2):
            print("  ANS mismatch", kn[i]); bad += 1
    # tags per T line, bold counts, stray (A) markers, em-dash
    sT = [l for l in src if l.startswith("T: ")]; kT = [l for l in kn if l.startswith("T: ")]
    for x, y in zip(sT, kT):
        tx = re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*", x); ty = re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*", y)
        if tx != ty or x.count(" || ") != y.count(" || "): print("  T mismatch", y[:60]); bad += 1
    for i, l in enumerate(kn):
        if not re.match(r"(\([A-D]\) |ANS: )", l) and re.search(r"\([A-D]\)", l): print("  stray", l[:80]); bad += 1
        if "—" in l or "–" in l: print("  dash", l[:60]); bad += 1
        if l.count("**") % 2: print("  odd bold", l[:70]); bad += 1
        if re.search(r"\([A-D]\)", l) is None and re.search(r"\((?:A|B|C|D)\)", l): bad += 1
    # per-entry line counts and Q refs
    def entries(lines):
        out, cur = [], None
        for l in lines:
            if l.startswith("=== "): cur = [l]; out.append(cur)
            elif cur is not None: cur.append(l)
        return out
    for e1, e2 in zip(entries(src), entries(kn)):
        while e1 and e1[-1] == "": e1.pop()
        while e2 and e2[-1] == "": e2.pop()
        if len(e1) != len(e2): print("  line count", e1[0]); bad += 1
        k1 = [l[:2] if not l.startswith("(") else l[:3] for l in e1]; k2 = [l[:2] if not l.startswith("(") else l[:3] for l in e2]
        if k1 != k2 and False: pass
        # bold count
        b1 = sum(l.count("**") for l in e1 if l[:2] in ("E:", "S:", "T:")); b2 = sum(l.count("**") for l in e2 if l[:2] in ("E:", "S:", "T:"))
        if b1 != b2: print("  bold count", e1[0][:12], b1, b2)
        if re.findall(r"Q\{\{.*?\}\}", "\n".join(e1)) != re.findall(r"Q\{\{.*?\}\}", "\n".join(e2)): print("  Qref", e1[0]); bad += 1
print("entries", tot, "bad", bad)
