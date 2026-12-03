import json, glob, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad = re.compile("[\u00c2\u00c3\u00e2][\u0080-\u00bf\u20ac\u2122\u0153\u0161\u017e\u0178\u2018\u2019\u201c\u201d\u2020\u2021\u2026\u2030\u0160\u2039\u203a]|\u00e2\u20ac")
def fix(s):
    if not isinstance(s, str) or not bad.search(s): return s
    try: return s.encode("cp1252").decode("utf-8")
    except Exception:
        try: return s.encode("latin-1").decode("utf-8")
        except Exception: return s
n = 0; tot = 0
for f in glob.glob("chap/*.jsonl") + ["survivors.jsonl"]:
    out = []
    for ln in open(f, encoding="utf-8"):
        r = json.loads(ln); tot += 1; ch = False
        for k in ("stem", "tags", "tags_all", "expl"):
            if k in r:
                v = fix(r[k])
                if v != r[k]: r[k] = v; ch = True
        o2 = [fix(o) for o in r["opts"]]
        if o2 != r["opts"]: r["opts"] = o2; ch = True
        n += ch; out.append(json.dumps(r, ensure_ascii=False))
    open(f, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("records fixed", n, "of", tot)
rem = 0
for f in glob.glob("chap/*.jsonl"):
    for ln in open(f, encoding="utf-8"):
        if bad.search(ln) or "\ufffd" in ln: rem += 1
print("still suspicious", rem)
