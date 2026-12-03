import json, os, glob, collections, re, sys
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
recs = {}
order = []
for ln in open("unified.jsonl", encoding="utf-8"):
    r = json.loads(ln); recs[r["gid"]] = r; order.append(r["gid"])
auto = json.load(open("dedup_auto.json", encoding="utf-8"))
REMOVE = {}   # later -> earlier
SEE = {}
for k, v in auto.items():
    v = sorted(v); first = v[0]
    for g in v[1:]: REMOVE[g] = first
for f in sorted(glob.glob("dedup/dd_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        p = [x.strip() for x in ln.split("|")]
        if len(p) >= 3 and p[0] in ("REMOVE", "SEE") and p[1] in recs and p[2] in recs and p[1] != p[2]:
            if p[1] in REMOVE or p[1] in SEE: continue
            (REMOVE if p[0] == "REMOVE" else SEE)[p[1]] = p[2]
def final(g, kinds):
    seen = set()
    while True:
        if g in seen: break
        seen.add(g)
        if g in REMOVE and "R" in kinds: g = REMOVE[g]
        elif g in SEE and "S" in kinds: g = SEE[g]
        else: break
    return g
# a SEE target that was removed follows the removal chain; a SEE pointing at itself is dropped
for g in list(SEE):
    t = final(SEE[g], "R")
    if t == g or g in REMOVE: SEE.pop(g, None)
    else: SEE[g] = t
merged_tags = collections.defaultdict(list)
for g, e in REMOVE.items():
    t = final(e, "R")
    if recs[g]["tags"]: merged_tags[t].append(recs[g]["tags"])
    REMOVE[g] = t
surv = []
for g in order:
    if g in REMOVE or recs[g]["bad"]: continue
    r = recs[g]
    extra = [t for t in merged_tags.get(g, []) if t and t not in r["tags"]]
    r["tags_all"] = " / ".join(x for x in [r["tags"]] + extra if x)
    if g in SEE: r["see"] = SEE[g]
    surv.append(r)
json.dump({"remove": REMOVE, "see": SEE}, open("dedup_final.json", "w"))
with open("survivors.jsonl", "w", encoding="utf-8") as f:
    for r in surv:
        r = {k: v for k, v in r.items() if not k.startswith("_")}
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
c = collections.Counter(r["src"] for r in surv)
print("total", len(recs), "removed", len(REMOVE), "see", len(SEE), "survivors", len(surv)); print(dict(c))
print("en", sum(1 for r in surv if r["lang"] == "en"), "kn", sum(1 for r in surv if r["lang"] == "kn"))
