import re, glob, os, collections
def parse(text):
    ents = collections.OrderedDict(); cur = None; heads = 0
    for ln in text.splitlines():
        ln = ln.rstrip()
        if ln.startswith("### ") or ln.startswith("## "): heads += 1; continue
        m = re.match(r"^=== (\S+) \| (.*)$", ln)
        if m:
            cur = {"hdr": ln, "opts": [], "ans": "", "kinds": [], "raw": []}; ents[m.group(1)] = cur; continue
        if cur is None or not ln.strip(): continue
        cur["raw"].append(ln)
        mo = re.match(r"^\(([A-D])\) (.*)$", ln)
        if mo and not cur["ans"]: cur["opts"].append((mo.group(1), mo.group(2))); cur["kinds"].append("O"); continue
        if ln.startswith("ANS: "): cur["ans"] = ln[5:]; cur["kinds"].append("A"); continue
        mp = re.match(r"^([ETIS]): ", ln)
        cur["kinds"].append(mp.group(1) if mp else "L")
    return heads, ents
en_h = kn_h = 0; en = collections.OrderedDict(); kn = collections.OrderedDict()
for f in sorted(glob.glob("parts17m/src_*.txt")):
    h, e = parse(open(f, encoding="utf-8-sig").read()); en_h += h; en.update(e)
for f in sorted(glob.glob("parts17mk/src_*.txt")):
    h, e = parse(open(f, encoding="utf-8-sig").read()); kn_h += h; kn.update(e)
bad = 0
print("headings", en_h, kn_h, "entries", len(en), len(kn), "same order:", list(en) == list(kn))
for i in en:
    if i not in kn: print("MISSING", i); bad += 1; continue
    a, b = en[i], kn[i]; pr = []
    if a["hdr"] != b["hdr"]: pr.append("header")
    if a["kinds"] != b["kinds"]: pr.append("structure " + "".join(a["kinds"]) + " vs " + "".join(b["kinds"]))
    if a["ans"][:3] != b["ans"][:3]: pr.append("ANS letter")
    elif dict(b["opts"]).get(b["ans"][1:2], "").strip() != b["ans"][3:].strip(): pr.append("ANS text != option")
    rb = "\n".join(b["raw"]); ra = "\n".join(a["raw"])
    if rb.count("**") % 2: pr.append("odd **")
    if rb.count("(") != rb.count(")"): pr.append("unbalanced brackets")
    if rb.count("!!") % 2: pr.append("odd !!")
    na = collections.Counter(re.findall(r"\d+", ra)); nb = collections.Counter(re.findall(r"\d+", rb))
    lost = {k: v for k, v in (na - nb).items()}
    if lost: pr.append(f"numbers lost {lost}")
    if "I: " in "\n".join(l[:3] for l in b["raw"]): pr.append("I line left")
    if pr: bad += 1; print(i, "; ".join(pr))
print("problems", bad)
