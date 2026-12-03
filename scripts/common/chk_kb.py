import re, glob, os, collections
# compare parts17kb (bracketed) with parts17k (plain Kannada) and parts17a (English)
def parse(text):
    ents = []; cur = None; heads = []
    for ln in text.splitlines():
        ln = ln.rstrip()
        if ln.startswith("### ") or ln.startswith("## "):
            heads.append(ln); continue
        m = re.match(r"^=== (\S+) \| (.*)$", ln)
        if m:
            cur = {"id": m.group(1), "hdr": ln, "opts": [], "ans": "", "kinds": [], "raw": []}
            ents.append(cur); continue
        if cur is None or not ln.strip(): continue
        cur["raw"].append(ln)
        mo = re.match(r"^\(([A-D])\) (.*)$", ln)
        if mo and not cur["ans"]: cur["opts"].append((mo.group(1), mo.group(2))); cur["kinds"].append("O"); continue
        if ln.startswith("ANS: "): cur["ans"] = ln[5:]; cur["kinds"].append("A"); continue
        mp = re.match(r"^([ETIS]): ", ln)
        cur["kinds"].append(mp.group(1) if mp else "L")
    return heads, ents
def load(d, stem):
    fs = sorted(glob.glob(f"{d}/src_{stem}_*.txt"))
    return "\n".join(open(f, encoding="utf-8-sig").read() for f in fs), len(fs)
strip_en = lambda s: re.sub(r"\s*\((?=[^)]*[A-Za-z]{2})[^()]*\)", "", s)
bad = 0; tot = 0; nbr = 0; dens = []
for src in sorted(glob.glob("parts17a/src_*.txt")):
    stem = os.path.basename(src)[4:-4]
    tk, nk = load("parts17k", stem); tb, nb = load("parts17kb", stem)
    if nk != nb: print(stem, "CHUNK COUNT", nk, nb); bad += 1
    hk, ek = parse(tk); hb, eb = parse(tb)
    if len(hk) != len(hb): print(stem, "HEADINGS", len(hk), len(hb)); bad += 1
    if [e["id"] for e in ek] != [e["id"] for e in eb]:
        print(stem, "ID LIST DIFF", len(ek), len(eb), [i for i in [e["id"] for e in ek] if i not in [e["id"] for e in eb]][:8]); bad += 1; continue
    for a, b in zip(ek, eb):
        tot += 1; pr = []
        if a["hdr"] != b["hdr"]: pr.append("header changed")
        if a["kinds"] != b["kinds"]: pr.append("line structure changed")
        L = b["ans"][1:2]
        if a["ans"][:3] != b["ans"][:3]: pr.append("ANS letter changed")
        elif dict(b["opts"]).get(L, "").strip() != b["ans"][3:].strip(): pr.append("ANS text != option text")
        ra = "\n".join(a["raw"]); rb = "\n".join(b["raw"])
        if ra.count("!!") != rb.count("!!"): pr.append("!! count")
        if rb.count("**") % 2: pr.append("odd **")
        if ra.count("**") != rb.count("**"): pr.append(f"** {ra.count('**')}->{rb.count('**')}")
        if sorted(re.findall(r"Q\{\{\w+\}\}", ra)) != sorted(re.findall(r"Q\{\{\w+\}\}", rb)): pr.append("Qref")
        body = "\n".join(re.sub(r"^\([A-D]\) ", "", l) for l in b["raw"] if not l.startswith("ANS: "))
        body0 = "\n".join(re.sub(r"^\([A-D]\) ", "", l) for l in a["raw"] if not l.startswith("ANS: "))
        if len(re.findall(r"\([A-D]\)", body)) != len(re.findall(r"\([A-D]\)", body0)): pr.append("new stray (A)-(D)")
        if "[" in rb.replace("[", "", ra.count("[")) : pr.append("square bracket")
        # numbers: digits outside English brackets must be unchanged
        na = collections.Counter(re.findall(r"\d+", ra)); nb2 = collections.Counter(re.findall(r"\d+", rb))
        if (na - nb2): pr.append(f"numbers lost {dict(na - nb2)}")
        k = len(re.findall(r"\((?=[^)]*[A-Za-z]{2})[^()]*\)", rb)) - len(re.findall(r"\((?=[^)]*[A-Za-z]{2})[^()]*\)", ra))
        nbr += k; dens.append(k)
        if rb.count("(") != rb.count(")"): pr.append("unbalanced brackets")
        if pr: bad += 1; print(stem, a["id"], "; ".join(pr))
print("entries", tot, "problems", bad, "brackets added", nbr, "avg per entry", round(nbr / max(tot, 1), 1), "entries with 0 brackets", sum(1 for x in dens if x <= 0))

