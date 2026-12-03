import re, glob, os, sys
SP = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
stems = ["267_d", "267_e", "268_a", "268_b"]

def parse(text):
    ents = []; cur = None; heads = []
    for ln in text.splitlines():
        ln = ln.rstrip()
        if ln.startswith("### ") or ln.startswith("## "):
            heads.append(ln); continue
        m = re.match(r"^=== (\S+) \| (.*)$", ln)
        if m:
            cur = {"id": m.group(1), "hdr": ln, "opts": [], "ans": "", "n": {"E": 0, "T": 0, "S": 0}, "stem": 0, "raw": [], "t": ""}
            ents.append(cur); continue
        if cur is None or not ln.strip(): continue
        cur["raw"].append(ln)
        mo = re.match(r"^\(([A-D])\) (.*)$", ln)
        if mo and not cur["ans"]: cur["opts"].append((mo.group(1), mo.group(2))); continue
        if ln.startswith("ANS: "): cur["ans"] = ln[5:]; continue
        mp = re.match(r"^([ETS]): ", ln)
        if mp:
            cur["n"][mp.group(1)] += 1
            if mp.group(1) == "T": cur["t"] = ln
            continue
        if not cur["ans"]: cur["stem"] += 1
    return heads, ents

bad = 0; tot = 0
for s in stems:
    src = open(f"{SP}\\m26\\src_{s}.txt", encoding="utf-8-sig").read()
    chunks = sorted(glob.glob(f"{SP}\\k26\\src_{s}_*.txt"))
    kn = "\n".join(open(c, encoding="utf-8").read() for c in chunks)
    h1, e1 = parse(src); h2, e2 = parse(kn)
    print(s, "chunks", len(chunks), "entries", len(e1), len(e2), "heads", len(h1), len(h2))
    if len(h1) != len(h2): bad += 1; print("HEADINGS differ")
    if [e["id"] for e in e1] != [e["id"] for e in e2]:
        print("ID LIST DIFF"); bad += 1; continue
    if "—" in kn or "–" in kn: print("dash found"); bad += 1
    for a, b in zip(e1, e2):
        tot += 1; pr = []
        if a["hdr"] != b["hdr"]: pr.append("header")
        if [o[0] for o in a["opts"]] != [o[0] for o in b["opts"]]: pr.append("opts")
        if a["ans"][:3] != b["ans"][:3]: pr.append("ANS letter")
        else:
            ot = dict(b["opts"]).get(b["ans"][1:2], "")
            if ot != b["ans"][4:]: pr.append("ANS text != opt")
        if a["n"] != b["n"]: pr.append(f"ETS {a['n']} {b['n']}")
        if a["stem"] != b["stem"]: pr.append(f"stem {a['stem']} {b['stem']}")
        ra = "\n".join(a["raw"]); rb = "\n".join(b["raw"])
        if ra.count("!!") != rb.count("!!"): pr.append("!!")
        if rb.count("**") % 2: pr.append("odd **")
        if ra.count("**") != rb.count("**"): pr.append(f"bold {ra.count('**')}->{rb.count('**')}")
        if sorted(re.findall(r"\d+", ra)) != sorted(re.findall(r"\d+", rb)):
            from collections import Counter
            ca = Counter(re.findall(r"\d+", ra)); cb = Counter(re.findall(r"\d+", rb))
            pr.append("numbers: missing %s extra %s" % (dict(ca - cb), dict(cb - ca)))
        body = re.sub(r"^\([A-D]\) ", "", "\n".join(l for l in b["raw"] if not l.startswith("ANS: ")), flags=re.M)
        if re.search(r"\([A-D]\)", body): pr.append("stray (A)-(D)")
        if re.search(r"\(\s*[A-Z]\s*\)", rb.replace("(A) ", "")) and False: pass
        la = re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*", a["t"]); lb = re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*", b["t"])
        if la != lb: pr.append(f"T labels {la} {lb}")
        if a["t"].count(" || ") != b["t"].count(" || "): pr.append("T sep")
        if re.findall(r"Q\{\{\w+\}\}", ra) != re.findall(r"Q\{\{\w+\}\}", rb): pr.append("Qref")
        if pr: bad += 1; print(a["id"], "; ".join(pr))
print("entries checked", tot, "problems", bad)
