import re, glob, os, sys
drop_extra = sys.argv[1:]          # e.g. extras_17Z.md:PM11
fixes = []; drops = [tuple(x.split(":")) for x in drop_extra]
for f in sorted(glob.glob("parts17m/extracheck_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        if not ln.strip(): continue
        m = re.match(r"^\s*(\S+)\s*\|\s*after=(\S+)\s*\|\s*(FIX|DROPBLOCK)\s*\|\s*(.*)$", ln)
        if not m: print("unparsed:", ln[:80]); continue
        fn, i, act, rest = m.groups()
        if act == "DROPBLOCK": drops.append((fn, i)); continue
        mm = re.match(r"OLD:\s*(.*?)\s*=>\s*NEW:\s*(.*)$", rest)
        if not mm: print("unparsed fix:", ln[:80]); continue
        fixes.append((fn, i, mm.group(1), mm.group(2)))
for fn in sorted(set([x[0] for x in fixes] + [x[0] for x in drops])):
    p = os.path.join("parts17m", fn); t = open(p, encoding="utf-8-sig").read()
    blocks = re.split(r"(?m)^(?=## after=)", t); out = []
    for b in blocks:
        m = re.match(r"## after=(\S+)", b)
        if not m: out.append(b); continue
        i = m.group(1)
        if (fn, i) in drops: print("dropped block", fn, i); continue
        for f2, i2, old, new in fixes:
            if f2 == fn and i2 == i:
                if old in b: b = b.replace(old, new); print("fixed", fn, i, "|", old[:40], "=>", new[:50])
                else: print("already fixed or OLD not found:", fn, i, old[:40])
        out.append(b)
    open(p, "w", encoding="utf-8").write("".join(out))
