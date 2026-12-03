import json, glob, os, collections, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); os.makedirs("chap", exist_ok=True)
cls = {}
for f in sorted(glob.glob("cls/out_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        p = [x.strip() for x in ln.split("|")]
        if len(p) >= 2 and re.match(r"H\d\d$|X$", p[1]): cls[p[0]] = p[1]
rs = [json.loads(l) for l in open("survivors.jsonl", encoding="utf-8")]
by = collections.defaultdict(list); miss = 0
for r in rs:
    c = cls.get(r["gid"])
    if not c: miss += 1; c = "XX"
    r["ch"] = c; by[c].append(r)
print("unclassified", miss)
for c in sorted(by):
    with open("chap/%s.jsonl" % c, "w", encoding="utf-8") as f:
        for r in by[c]: f.write(json.dumps(r, ensure_ascii=False) + "\n")
tot = 0
for c in sorted(by):
    en = sum(1 for r in by[c] if r["lang"] == "en"); kn = len(by[c]) - en
    print(c, len(by[c]), "en", en, "kn", kn); tot += len(by[c])
print("total", tot)
