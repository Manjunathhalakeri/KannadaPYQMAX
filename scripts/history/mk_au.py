import json, os, sys, re, collections
# usage: mk_au.py Hxx  -> hist/au/in_Hxx_NN.txt chunks + hist/au/order_Hxx.json
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); os.makedirs("au", exist_ok=True)
ch = sys.argv[1]; PER = int(sys.argv[2]) if len(sys.argv) > 2 else 22
rs = {}
order = []
for ln in open("chap/%s.jsonl" % ch, encoding="utf-8"):
    r = json.loads(ln); rs[r["gid"]] = r; order.append(r["gid"])
topics = {}; sub = {}; REMOVE = {}; SEE = {}; MOVE = {}
for ln in open("st/out_%s.txt" % ch, encoding="utf-8-sig").read().splitlines():
    p = [x.strip() for x in ln.split("|")]
    if not p or len(p) < 2: continue
    if p[0] == "TOPIC" and len(p) >= 4: topics[int(p[1])] = (p[2], p[3])
    elif p[0] == "SUB" and len(p) >= 3 and p[1] in rs: sub[p[1]] = int(p[2])
    elif p[0] == "REMOVE" and len(p) >= 3 and p[1] in rs and p[2] in rs and p[1] != p[2]: REMOVE[p[1]] = p[2]
    elif p[0] == "SEE" and len(p) >= 3 and p[1] in rs and p[2] in rs and p[1] != p[2]: SEE[p[1]] = p[2]
    elif p[0] == "MOVE" and len(p) >= 3 and p[1] in rs: MOVE[p[1]] = p[2]
def final(g):
    seen = set()
    while g in REMOVE and g not in seen:
        seen.add(g); g = REMOVE[g]
    return g
for g in list(SEE):
    t = final(SEE[g])
    if t == g or g in REMOVE or t in MOVE: SEE.pop(g)
    else: SEE[g] = t
extra_tags = collections.defaultdict(list)
for g, t in REMOVE.items():
    k = final(t)
    if rs[g].get("tags_all"): extra_tags[k].append(rs[g]["tags_all"])
keep = [g for g in order if g not in REMOVE and g not in MOVE]
# incoming moves from other chapters (only those not yet placed anywhere)
allrs = None
mv0 = json.load(open("moves.json")) if os.path.exists("moves.json") else {}
placed = set(json.load(open("placed.json"))) if os.path.exists("placed.json") else set()
inc = [g for g, t in mv0.items() if t == ch and g not in placed and g not in rs]
if inc:
    allrs = {}
    for ln in open("survivors.jsonl", encoding="utf-8"):
        r = json.loads(ln)
        if r["gid"] in inc: allrs[r["gid"]] = r
    for g in inc:
        if g in allrs: rs[g] = allrs[g]; order.append(g); keep.append(g)
last = max(topics) if topics else 1
for g in keep: sub.setdefault(g, last)
keep.sort(key=lambda g: (sub[g], order.index(g)))
# moves out are recorded globally
mv = json.load(open("moves.json")) if os.path.exists("moves.json") else {}
for g, t in MOVE.items(): mv[g] = t
json.dump(mv, open("moves.json", "w"))
def fmt(r):
    g = r["gid"]
    tags = r.get("tags_all") or r.get("tags") or ""
    more = [t for t in extra_tags.get(g, []) if t and t not in tags]
    tags = " / ".join(x for x in [tags] + more if x) or "Model"
    out = ["=== %s | %s | %s | %s" % (g, tags[:120], r["ans"], r["lang"])]
    if g in SEE: out.append("SEE: " + SEE[g])
    stem = r["stem"].split("\n")
    out.append("Q: " + stem[0]); out += ["   " + s for s in stem[1:]]
    for i, t in enumerate(r["opts"]): out.append("(%s) %s" % ("abcde"[i], t))
    if r.get("expl"): out.append("SRC: " + re.sub(r"\s+", " ", r["expl"])[:450])
    return "\n".join(out)
chunks = []
for i in range(0, len(keep), PER):
    part = keep[i:i + PER]; n = len(chunks) + 1
    open("au/in_%s_%02d.txt" % (ch, n), "w", encoding="utf-8").write("\n\n".join(fmt(rs[g]) for g in part) + "\n")
    chunks.append(part)
placed |= set(keep)
json.dump(sorted(placed), open("placed.json", "w"))
json.dump({"topics": topics, "sub": sub, "order": keep, "see": SEE, "chunks": chunks}, open("au/order_%s.json" % ch, "w", encoding="utf-8"), ensure_ascii=False)
print(ch, "in", len(order), "removed", len(REMOVE), "moved", len(MOVE), "see", len(SEE), "keep", len(keep), "chunks", len(chunks), "topics", len(topics))
