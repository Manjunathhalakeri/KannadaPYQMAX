import json, glob, os, re, collections, sys
# usage: unify.py -> unified.jsonl (all records with gid G#####), dedup_auto.json (auto-merged clusters), cand_pairs.jsonl (pairs for judging)
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
recs = []; bad = []
order = ["raw_comp", "raw_sel", "raw_kvs", "raw_cmp", "raw_o3016", "raw_o2997"]
files = []
for code in order:
    files += sorted(glob.glob("%s*.jsonl" % code)) if not code.startswith(("hi_out", "kn_out")) else sorted(glob.glob("%s_*.jsonl" % code))
for f in files:
    for ln in open(f, encoding="utf-8"):
        ln = ln.strip()
        if not ln: continue
        try: r = json.loads(ln)
        except Exception: bad.append((f, ln[:80])); continue
        r["file"] = os.path.basename(f); recs.append(r)
for i, r in enumerate(recs): r["gid"] = "G%05d" % (i + 1)
for r in recs:
    r.setdefault("opts", []); r["tags"] = "; ".join(r.get("tags") or []) if isinstance(r.get("tags"), list) else (r.get("tags") or ""); r["ans"] = (r.get("ans") or "?").lower(); r.setdefault("expl", ""); r.setdefault("ans", "?"); r.setdefault("lang", "en")
    r["stem"] = (r.get("stem") or "").strip(); r["opts"] = [str(o).strip() for o in r["opts"]]
    r["orig"] = r["lang"]; r["lang"] = "en"
    r["bad"] = (not r["stem"]) or len([o for o in r["opts"] if o]) < 2
print("records", len(recs), "bad", sum(r["bad"] for r in recs), "unparsable", len(bad), dict(collections.Counter(r["src"] for r in recs)))
with open("unified.jsonl", "w", encoding="utf-8") as f:
    for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
def toks(s):
    s = re.sub(r"[^0-9a-z]+", " ", s.lower())
    return [t for t in s.split() if len(t) > 1 or t.isdigit()]
for r in recs:
    r["_s"] = set(toks(r["stem"])); r["_o"] = set(t for o in r["opts"] for t in toks(o)); r["_t"] = r["_s"] | r["_o"]
    k = ord(r["ans"]) - 97 if r["ans"] in list("abcde") else -1
    r["_a"] = " ".join(toks(r["opts"][k])) if 0 <= k < len(r["opts"]) else ""
def jac(a, b): return len(a & b) / len(a | b) if a and b else 0.0
parent = {r["gid"]: r["gid"] for r in recs}
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[rb] = ra
sub = [r for r in recs if not r["bad"]]
df = collections.Counter(t for r in sub for t in r["_t"]); post = collections.defaultdict(list)
for idx, r in enumerate(sub):
    rare = sorted(r["_t"], key=lambda t: (df[t], t))[:8]; r["_rare"] = rare
    for t in rare:
        if df[t] <= 200: post[t].append(idx)
cand = []; seen = set(); n_auto = 0
for idx, r in enumerate(sub):
    cnt = collections.Counter()
    for t in r["_rare"]:
        if df[t] <= 200:
            for j in post[t]:
                if j > idx: cnt[j] += 1
    for j, c in cnt.items():
        if c < min(3, len(r["_rare"])) or (idx, j) in seen: continue
        seen.add((idx, j)); q = sub[j]
        js = jac(r["_s"], q["_s"]); jt = jac(r["_t"], q["_t"]); same = r["_a"] and r["_a"] == q["_a"]
        if js >= 0.9 and jt >= 0.88 and (same or jac(r["_o"], q["_o"]) >= 0.85): union(r["gid"], q["gid"]); n_auto += 1
        elif js >= 0.6 and jt >= 0.5: cand.append({"a": r["gid"], "b": q["gid"], "js": round(js, 2), "jt": round(jt, 2), "same_ans": bool(same)})
clusters = collections.defaultdict(list)
for r in recs: clusters[find(r["gid"])].append(r["gid"])
multi = {k: v for k, v in clusters.items() if len(v) > 1}
print("auto edges", n_auto, "clusters", len(multi), "removable", sum(len(v) - 1 for v in multi.values()))
json.dump(multi, open("dedup_auto.json", "w"), ensure_ascii=False)
with open("cand_pairs.jsonl", "w", encoding="utf-8") as f:
    for c in cand:
        if find(c["a"]) != find(c["b"]): f.write(json.dumps(c) + "\n")
print("candidate pairs", sum(1 for c in cand if find(c["a"]) != find(c["b"])))


