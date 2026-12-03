p = "hist/mk_au.py"
s = open(p, encoding="utf-8").read()
old = "keep = [g for g in order if g not in REMOVE and g not in MOVE]\n"
new = '''keep = [g for g in order if g not in REMOVE and g not in MOVE]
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
'''
assert old in s
s = s.replace(old, new)
s = s.replace('last = max(topics) if topics else 1\nfor g in keep: sub.setdefault(g, last)', 'last = max(topics) if topics else 1\nfor g in keep: sub.setdefault(g, last)')
s = s.replace('json.dump({"topics"', 'placed |= set(keep)\njson.dump(sorted(placed), open("placed.json", "w"))\njson.dump({"topics"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
