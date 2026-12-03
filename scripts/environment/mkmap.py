import io, glob, json, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
m = {}
for f in sorted(glob.glob("cls/out_*.txt")):
    for l in io.open(f, encoding="utf-8-sig"):
        p = [x.strip() for x in l.split("|")]
        if len(p) >= 2 and p[0].startswith("G"): m[p[0]] = p[1]
inp = sum(1 for f in glob.glob("cls/in_*.txt") for l in io.open(f, encoding="utf-8") if l.strip())
print("input", inp, "classified", len(m))
m2 = {g: c for g, c in m.items() if c != "X"}
json.dump(m2, open("cls_map.json", "w"))
print(sorted(collections.Counter(m.values()).items()))
