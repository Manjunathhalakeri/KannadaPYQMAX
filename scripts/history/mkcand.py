import json, os, collections, sys
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
os.makedirs("dedup", exist_ok=True)
tag = sys.argv[1] if len(sys.argv) > 1 else "en"
recs = {}
for ln in open("unified.jsonl", encoding="utf-8"):
    r = json.loads(ln); recs[r["gid"]] = r
pairs = [json.loads(l) for l in open("cand_pairs.jsonl", encoding="utf-8")]
pairs = [p for p in pairs if recs[p["a"]]["lang"] == ("kn" if tag == "kn" else "en")]
pairs.sort(key=lambda p: p["a"])
def fmt(r):
    o = "  ".join("(%s) %s" % ("abcde"[i], t) for i, t in enumerate(r["opts"]))
    return "%s [%s | %s]\n  %s\n  %s\n  ANS: %s" % (r["gid"], r["src"], r["tags"][:40], r["stem"].replace("\n", " / "), o, r["ans"])
per = 130; n = 0
for i in range(0, len(pairs), per):
    chunk = pairs[i:i + per]; n += 1
    ids = []
    for p in chunk:
        for k in (p["a"], p["b"]):
            if k not in ids: ids.append(k)
    with open("dedup/cand_%s_%02d.txt" % (tag, n), "w", encoding="utf-8") as f:
        f.write("QUESTIONS (ID order = position; the smaller ID is the earlier question)\n\n")
        for k in sorted(ids): f.write(fmt(recs[k]) + "\n\n")
        f.write("PAIRS (earlierID laterID)\n")
        for p in chunk: f.write("%s %s\n" % (p["a"], p["b"]))
print(tag, "pairs", len(pairs), "chunks", n)
