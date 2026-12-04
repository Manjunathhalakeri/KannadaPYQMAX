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
pre = json.load(open("pre_map.json", encoding="utf-8"))
m2.update(pre)
print("with premap", len(m2))
json.dump(m2, open("cls_map.json", "w"))
print(sorted(collections.Counter(m.values()).items()))
