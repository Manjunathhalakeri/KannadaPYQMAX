import re, glob, os, sys
# structure parity check: parts17a/src_<stem>.txt vs parts17k/src_<stem>_NN.txt
def parse(text):
    ents = []; cur = None; heads = []
    for ln in text.splitlines():
        ln = ln.rstrip()
        if ln.startswith("### ") or ln.startswith("## "):
            heads.append(ln); continue
        m = re.match(r"^=== (\S+) \| (.*)$", ln)
        if m:
            cur = {"id": m.group(1), "hdr": ln, "opts": [], "ans": "", "pre": [], "n": {"E": 0, "T": 0, "I": 0, "S": 0}, "stemlines": 0, "raw": []}
            ents.append(cur); continue
        if cur is None or not ln.strip(): continue
        cur["raw"].append(ln)
        mo = re.match(r"^\(([A-D])\) (.*)$", ln)
        if mo and not cur["ans"]: cur["opts"].append((mo.group(1), mo.group(2))); continue
        if ln.startswith("ANS: "): cur["ans"] = ln[5:]; continue
        mp = re.match(r"^([ETIS]): ", ln)
        if mp: cur["n"][mp.group(1)] += 1; continue
        if not cur["ans"]: cur["stemlines"] += 1
    return heads, ents

bad = 0; tot = 0
for src in sorted(glob.glob("parts17a/src_*.txt")):
    stem = os.path.basename(src)[4:-4]
    chunks = sorted(glob.glob(f"parts17k/src_{stem}_*.txt"))
    if not chunks:
        print("MISSING", stem); bad += 1; continue
    kn = "\n".join(open(c, encoding="utf-8-sig").read() for c in chunks)
    h1, e1 = parse(open(src, encoding="utf-8-sig").read()); h2, e2 = parse(kn)
    if len(h1) != len(h2): print(stem, "HEADINGS", len(h1), len(h2)); bad += 1
    if [e["id"] for e in e1] != [e["id"] for e in e2]:
        print(stem, "ID LIST DIFF", len(e1), len(e2), [i for i in [e["id"] for e in e1] if i not in [e["id"] for e in e2]][:8]); bad += 1; continue
    for a, b in zip(e1, e2):
        tot += 1
        pr = []
        if a["hdr"] != b["hdr"]: pr.append("header changed")
        if [o[0] for o in a["opts"]] != [o[0] for o in b["opts"]]: pr.append(f"options {len(a['opts'])}->{len(b['opts'])}")
        if a["ans"][:3] != b["ans"][:3]: pr.append(f"ANS letter {a['ans'][:3]}->{b['ans'][:3]}")
        else:
            L = b["ans"][1:2]; ot = dict(b["opts"]).get(L, "")
            if ot.strip() != b["ans"][3:].strip(): pr.append("ANS text != option text")
        if a["n"] != b["n"]: pr.append(f"ETIS {a['n']}->{b['n']}")
        if a["stemlines"] != b["stemlines"]: pr.append(f"stem lines {a['stemlines']}->{b['stemlines']}")
        ra = "\n".join(a["raw"]); rb = "\n".join(b["raw"])
        if ra.count("!!") != rb.count("!!"): pr.append(f"!! {ra.count('!!')}->{rb.count('!!')}")
        if rb.count("**") % 2: pr.append("odd **")
        if sorted(re.findall(r"Q\{\{\w+\}\}", ra)) != sorted(re.findall(r"Q\{\{\w+\}\}", rb)): pr.append("Qref")
        if sorted(re.findall(r"\d+", ra)) != sorted(re.findall(r"\d+", rb)): pr.append("numbers differ")
        body_wo = re.sub(r"^\([A-D]\) ", "", "\n".join(l for l in b["raw"] if not l.startswith("ANS: ")), flags=re.M)
        if re.search(r"\([A-D]\)", body_wo): pr.append("stray (A)-(D)")
        if re.search(r"[A-Za-z]{4,}", re.sub(r"\b(Article|UPSC|KPSC|NDA|CDS|CAPF|SSC|RRB|CAG|EVM|VVPAT|NOTA|GST|List|Lok|Rajya|Sabha)\b", "", rb)) and len(re.findall(r"[A-Za-z]{4,}", rb)) > 12: pr.append("much English left")
        if pr: bad += 1; print(stem, a["id"], "; ".join(pr))
print("entries checked", tot, "problems", bad)
