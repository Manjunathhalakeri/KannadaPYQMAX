import json, glob, os, re, collections, sys
# usage: unify.py  -> hist/unified.jsonl (all records with gid), hist/dedup_auto.json (clusters), hist/cand_pairs.jsonl
H = os.path.dirname(os.path.abspath(__file__))
os.chdir(H)
recs = []; bad = []
order = ["ssc", "rrb", "cseA", "cseM", "cseX", "chap", "y33a", "y33m", "imgMed", "imgAnc", "imgMod", "brk"]
files = []
for code in order:
    files += sorted(glob.glob("raw/%s*.jsonl" % code))
for f in files:
    for ln in open(f, encoding="utf-8"):
        ln = ln.strip()
        if not ln: continue
        try: r = json.loads(ln)
        except Exception: bad.append((f, ln[:80])); continue
        r["file"] = os.path.basename(f)
        recs.append(r)
for i, r in enumerate(recs): r["gid"] = "H%05d" % (i + 1)
ok = []
for r in recs:
    r.setdefault("opts", []); r.setdefault("tags", ""); r.setdefault("expl", ""); r.setdefault("ans", "?"); r.setdefault("lang", "en")
    r["stem"] = (r.get("stem") or "").strip()
    r["opts"] = [str(o).strip() for o in r["opts"]]
    r["bad"] = (not r["stem"]) or len([o for o in r["opts"] if o]) < 2
    ok.append(r)
print("records", len(ok), "bad(no stem or <2 options)", sum(r["bad"] for r in ok), "unparsable lines", len(bad))
by = collections.Counter(r["src"] for r in ok); print(dict(by))
with open("unified.jsonl", "w", encoding="utf-8") as f:
    for r in ok: f.write(json.dumps(r, ensure_ascii=False) + "\n")

# ---------- duplicates (within each language) ----------
def toks(s):
    s = s.lower()
    s = re.sub(r"[^0-9a-zಀ-೿]+", " ", s)
    return [t for t in s.split() if len(t) > 1 or t.isdigit()]
for r in ok:
    r["_s"] = set(toks(r["stem"])); r["_o"] = set(t for o in r["opts"] for t in toks(o))
    r["_t"] = r["_s"] | r["_o"]
    k = ord(r["ans"]) - 97 if r["ans"] in "abcde" and r["ans"] != "?" else -1
    r["_a"] = " ".join(toks(r["opts"][k])) if 0 <= k < len(r["opts"]) else ""
def jac(a, b):
    if not a or not b: return 0.0
    return len(a & b) / len(a | b)
parent = {r["gid"]: r["gid"] for r in ok}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[rb] = ra
cand = []
for lang in ("en", "kn"):
    sub = [r for r in ok if r["lang"] == lang and not r["bad"]]
    df = collections.Counter(t for r in sub for t in r["_t"])
    post = collections.defaultdict(list)
    for idx, r in enumerate(sub):
        rare = sorted(r["_t"], key=lambda t: (df[t], t))[:8]
        r["_rare"] = rare
        for t in rare:
            if df[t] <= 150: post[t].append(idx)
    seen = set(); n_auto = 0
    for idx, r in enumerate(sub):
        cnt = collections.Counter()
        for t in r["_rare"]:
            if df[t] <= 150:
                for j in post[t]:
                    if j > idx: cnt[j] += 1
        for j, c in cnt.items():
            if c < min(3, len(r["_rare"])): continue
            q = sub[j]
            if (idx, j) in seen: continue
            seen.add((idx, j))
            js = jac(r["_s"], q["_s"]); jt = jac(r["_t"], q["_t"])
            same_ans = r["_a"] and r["_a"] == q["_a"]
            if js >= 0.9 and jt >= 0.88 and (same_ans or jac(r["_o"], q["_o"]) >= 0.85):
                union(r["gid"], q["gid"]); n_auto += 1
            elif js >= 0.6 and jt >= 0.5:
                cand.append({"a": r["gid"], "b": q["gid"], "js": round(js, 2), "jt": round(jt, 2), "same_ans": bool(same_ans)})
    print(lang, "records", len(sub), "auto-dup edges", n_auto)
clusters = collections.defaultdict(list)
for r in ok: clusters[find(r["gid"])].append(r["gid"])
multi = {k: v for k, v in clusters.items() if len(v) > 1}
print("auto clusters", len(multi), "records removable", sum(len(v) - 1 for v in multi.values()))
json.dump(multi, open("dedup_auto.json", "w"), ensure_ascii=False)
with open("cand_pairs.jsonl", "w", encoding="utf-8") as f:
    for c in cand:
        if find(c["a"]) != find(c["b"]): f.write(json.dumps(c) + "\n")
print("candidate pairs (not auto)", sum(1 for c in cand if find(c["a"]) != find(c["b"])))
