import re, glob, os, collections, shutil
LABEL = {"M": "Mnemonic", "X": "Elimination", "F": "Special point"}
tips = collections.OrderedDict(); kinds = collections.Counter(); problems = []
for f in sorted(glob.glob("parts17m/tips_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        if not ln.strip(): continue
        m = re.match(r"^\s*(\S+)\s*\|\s*([MXFN])\s*\|\s*(.*)$", ln)
        if not m:
            problems.append(f"{os.path.basename(f)}: unparsed line: {ln[:70]}"); continue
        i, k, t = m.group(1), m.group(2), m.group(3).strip()
        t = t.replace(chr(0x2014), ", ").replace(chr(0x2013), "-").replace("||", ";")
        t = re.sub(r"\(([A-D])\)", lambda mm: "(" + mm.group(1).lower() + ")", t)
        tips.setdefault(i, [])
        if k == "N" or not t: continue
        if any(k2 == k for k2, _ in tips[i]): continue
        if k in ("M", "F") and any(k2 in ("M", "F") for k2, _ in tips[i]): continue
        tips[i].append((k, t)); kinds[k] += 1
# apply checker corrections
fixed = dropped = unmatched = 0
for f in sorted(glob.glob("parts17m/tipcheck_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        m = re.match(r"^\s*(\S+)\s*\|\s*([MXF])\s*\|\s*(FIX|DROP)\s*\|\s*(.*)$", ln)
        if not m:
            if ln.strip(): problems.append(f"{os.path.basename(f)}: unparsed check line: {ln[:70]}")
            continue
        i, k, act, t = m.group(1), m.group(2), m.group(3), m.group(4).strip()
        cur_list = tips.get(i, [])
        idx = [n for n, (k2, _) in enumerate(cur_list) if k2 == k]
        if not idx: unmatched += 1; problems.append(f"check line has no matching tip: {i} {k}"); continue
        if act == "DROP": del cur_list[idx[0]]; dropped += 1; kinds[k] -= 1
        else:
            t = t.replace(chr(0x2014), ", ").replace(chr(0x2013), "-").replace("||", ";")
            t = re.sub(r"\(([A-D])\)", lambda mm: "(" + mm.group(1).lower() + ")", t)
            cur_list[idx[0]] = (k, t); fixed += 1
print("checker fixes applied", fixed, "dropped", dropped, "unmatched", unmatched)
missing = []; total = 0; none = 0
for src in sorted(glob.glob("parts17a/src_*.txt")):
    out = []; cur = None
    for ln in open(src, encoding="utf-8-sig").read().split("\n"):
        m = re.match(r"^=== (\S+) \| ", ln)
        if m:
            cur = m.group(1); total += 1
            if cur not in tips: missing.append(cur)
        if ln.startswith("I: "): continue
        if ln.startswith("T: "):
            parts = tips.get(cur, [])
            order = {"M": 0, "F": 0, "X": 1}
            parts = sorted(parts, key=lambda p: order[p[0]])
            if not parts: none += 1; continue
            out.append("T: " + " || ".join(f"**{LABEL[k]}:** {t}" for k, t in parts)); continue
        out.append(ln)
    open(os.path.join("parts17m", os.path.basename(src)), "w", encoding="utf-8").write("\n".join(out))
shutil.copy("parts17a/tables.md", "parts17m/tables.md"); shutil.copy("parts17a/meta.txt", "parts17m/meta.txt")
print("entries", total, "with tips", total - none - len(missing), "blank", none, "missing ids", len(missing), missing[:10])
print("kinds", dict(kinds)); print("problems", len(problems)); print("\n".join(problems[:10]))

