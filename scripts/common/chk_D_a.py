import re, sys, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
M, K = sys.argv[1], sys.argv[2]
src = open(M + r"\src_D.txt", encoding="utf-8-sig").read().split("\n")
idx = [i for i, l in enumerate(src) if l.startswith("=== ")]
src = src[:idx[15]]
kn = []
for n in ("01", "02", "03"):
    kn += open(K + rf"\src_D_{n}.txt", encoding="utf-8-sig").read().split("\n")
def counts(lines):
    c = collections.Counter()
    for l in lines:
        if l.startswith("### ") or l.startswith("## "): c["head"] += 1
        elif l.startswith("=== "): c["ent"] += 1
        elif l.startswith("ANS: "): c["ans"] += 1
        elif re.match(r"^\([A-D]\) ", l): c["opt"] += 1
        elif re.match(r"^[ETS]: ", l): c[l[0]] += 1
        elif l.strip(): c["stem"] += 1
    return dict(sorted(c.items()))
print("EN", counts(src)); print("KN", counts(kn)); print("equal", counts(src) == counts(kn))
def parse(lines):
    ents = collections.OrderedDict(); cur = None
    for ln in lines:
        ln = ln.rstrip()
        if ln.startswith("#"): continue
        m = re.match(r"^=== (\S+) \| (.*)$", ln)
        if m: cur = {"hdr": ln, "opts": {}, "ans": "", "kinds": [], "raw": []}; ents[m.group(1)] = cur; continue
        if cur is None or not ln.strip(): continue
        cur["raw"].append(ln)
        mo = re.match(r"^\(([A-D])\) (.*)$", ln)
        if mo and not cur["ans"]: cur["opts"][mo.group(1)] = mo.group(2); cur["kinds"].append("O"); continue
        if ln.startswith("ANS: "): cur["ans"] = ln[5:]; cur["kinds"].append("A"); continue
        mp = re.match(r"^([ETS]): ", ln); cur["kinds"].append(mp.group(1) if mp else "L")
    return ents
a, b = parse(src), parse(kn)
print("ids same", list(a) == list(b), len(a), len(b))
labs = lambda s: re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*", s)
for i in a:
    x, y = a[i], b[i]; pr = []
    if x["hdr"] != y["hdr"]: pr.append("header")
    if x["kinds"] != y["kinds"]: pr.append("structure")
    if x["ans"][:3] != y["ans"][:3]: pr.append("ANS letter")
    if y["opts"].get(y["ans"][1:2], "") != y["ans"][4:]: pr.append("ANS text")
    ra, rb = "\n".join(x["raw"]), "\n".join(y["raw"])
    for l1, l2 in zip(x["raw"], y["raw"]):
        if l1.startswith("T: ") and labs(l1) != labs(l2): pr.append("labels")
        if l1.count(" || ") != l2.count(" || "): pr.append("sep")
        if l2.count("**") % 2: pr.append("odd ** line " + l2[:12])
        if l2.count("(") != l2.count(")"): pr.append("brackets line " + l2[:12])
        b1, b2 = l1.count("**") // 2, l2.count("**") // 2
        if b1 != b2: pr.append(f"bold {b1}->{b2} in {l2[:14]}")
    lost = dict(collections.Counter(re.findall(r"\d+", ra)) - collections.Counter(re.findall(r"\d+", rb)))
    if lost: pr.append(f"numbers lost {lost}")
    body = "\n".join(l for l in y["raw"] if not re.match(r"^\([A-D]\) |^ANS: ", l))
    if re.search(r"\([A-D]\)", body): pr.append("stray (A)-(D)")
    if re.search("[—–]", rb): pr.append("dash")
    if re.search(r"[೦-೯]", rb): pr.append("kannada digits")
    if x["raw"] and re.findall(r"Q\{\{\w+\}\}", ra) != re.findall(r"Q\{\{\w+\}\}", rb): pr.append("Qref")
    print(i, "brackets(en)", len(re.findall(r"\([^()]*[A-Za-z]{3,}[^()]*\)", rb)), "OK" if not pr else pr)
