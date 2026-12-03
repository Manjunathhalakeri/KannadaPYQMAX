import io, re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
# check_en.py [merge]: validate au_en_raw vs au_enin; with 'merge' write au_en/ = translated + untranslated (dropped) Kannada blocks in original order
def parse(txt):
    d = {}
    for blk in re.split(r"\n(?====\s)", "\n" + txt):
        blk = blk.strip("\n"); m = re.match(r"^=== (G\d{5}) \|", blk)
        if m: d[m.group(1)] = blk
    return d
bad = []; ok = 0; miss = 0
for f in sorted(glob.glob("au_enin/out_S*_*.txt")):
    b = os.path.basename(f)[4:-4]; e = "au_en_raw/out_%s.txt" % b
    if not os.path.exists(e): miss += 1; continue
    k = parse(io.open(f, encoding="utf-8-sig").read()); t = io.open(e, encoding="utf-8-sig").read(); n = parse(t); p = 0
    if re.search(r"[\u0c80-\u0cff]", t): bad.append((b, "has Kannada")); p += 1
    if list(k) != list(n): bad.append((b, "ids differ kn %d en %d" % (len(k), len(n)))); p += 1
    for g, blk in n.items():
        L = blk.split("\n"); opts = [x for x in L if re.match(r"^\([A-E]\) ", x)]
        ans = [x for x in L if x.startswith("ANS: ")]
        ko = [x for x in k.get(g, "").split("\n") if re.match(r"^\([A-E]\) ", x)]
        good = len(opts) == len(ko) and len(ans) == 1 and any(x.startswith("E: ") for x in L)
        if good:
            m = re.match(r"^ANS: \(([A-E])\) (.*)$", ans[0]); good = bool(m) and ("(%s) %s" % m.groups()) in opts
            ka = [x for x in k[g].split("\n") if x.startswith("ANS: ")]
            if good and ka and ka[0][6] != ans[0][6]: bad.append((b, g + " ANSWER LETTER differs")); p += 1
        if not good: bad.append((b, "bad " + g)); p += 1
        body = "\n".join(x for x in L if not re.match(r"^\([A-E]\) ", x) and not x.startswith("ANS:") and not x.startswith("==="))
        if re.search(r"\([A-E]\)", body.replace("Assertion (A)", "").replace("Reason (R)", "")): bad.append((b, "capital bracket " + g)); p += 1
        if blk.count("**") % 2: bad.append((b, "unbalanced bold " + g)); p += 1
        if re.search(r"\*\*Mnemonic:\*\*[^|]*\|(?!\|)", blk.replace("||", "\x00")) and False: pass
    if not p: ok += 1
print("files ok", ok, "problem items", len(bad), "missing", miss)
for x in bad[:40]: print(x)
if len(sys.argv) > 1 and sys.argv[1] == "merge":
    os.makedirs("au_en", exist_ok=True); done = 0
    for f in sorted(glob.glob("au/out_S*_*.txt")):
        b = os.path.basename(f)[4:-4]; e = "au_en_raw/out_%s.txt" % b
        if not os.path.exists(e) or any(x[0] == b for x in bad): continue
        kn = [x.strip("\n") for x in re.split(r"\n(?====\s)", "\n" + io.open(f, encoding="utf-8-sig").read()) if x.strip()]
        en = parse(io.open(e, encoding="utf-8-sig").read()); out = []
        for blk in kn: 
            m = re.match(r"^=== (G\d{5}) \|", blk)
            out.append(en.get(m.group(1), blk) if m else blk)
        io.open("au_en/out_%s.txt" % b, "w", encoding="utf-8").write("\n\n".join(out) + "\n"); done += 1
    print("merged", done)
