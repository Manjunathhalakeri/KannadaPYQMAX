import re, sys
SP = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
stems = ["151_e", "151_f", "152_a", "152_b"]
tot = 0
cnt = {"M": 0, "X": 0, "F": 0, "N": 0}
nb = 0
for s in stems:
    src = open(f"{SP}\\parts15\\src_{s}.txt", encoding="utf-8").read()
    entries = {}
    order = []
    cur = None
    for ln in src.splitlines():
        if ln.startswith("=== "):
            cur = ln[4:].split("|")[0].strip()
            entries[cur] = []
            order.append(cur)
        elif ln.startswith("E:") and cur:
            entries[cur].append(ln[2:].strip())
    tot += len(order)
    tips = open(f"{SP}\\m15\\tips_{s}.txt", encoding="utf-8").read().splitlines()
    seen = []
    for t in tips:
        p = [x.strip() for x in t.split("|")]
        if len(p) != 3:
            print("BAD tip line", s, t); continue
        seen.append(p[0])
        cnt[p[1]] += 1
        if "—" in t or re.search(r"\([A-Z]\)", p[2]):
            print("FORMAT", t)
        words = len(p[2].split())
        if words > 40:
            print("LONG", p[0], words)
    for i in order:
        if i not in seen:
            print("MISSING tip", i)
    if [x for x in seen if x not in order]:
        print("EXTRA", s)
    bl = open(f"{SP}\\m15\\bold_{s}.txt", encoding="utf-8").read().splitlines()
    for b in bl:
        id_, rest = b.split(" | ", 1)
        nb += 1
        if id_ not in entries:
            print("bold unknown id", id_); continue
        for ph in rest.split(" ;; "):
            n = len(ph.split())
            if n < 3 or n > 14:
                print("WORDS", id_, n, ph)
            found = False
            for e in entries[id_]:
                for m in re.finditer(re.escape(ph), e):
                    found = True
                    a, z = m.span()
                    seg = e[a:z]
                    if "**" in seg:
                        print("CONTAINS **", id_, ph)
                    # crossing: count ** before a must be even
                    if e[:a].count("**") % 2 == 1:
                        print("INSIDE BOLD", id_, ph)
            if not found:
                print("NOT VERBATIM", id_, ph)
print("entries", tot, cnt, "bold entries", nb)
