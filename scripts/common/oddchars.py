import glob, collections, unicodedata, sys
d = sys.argv[1]
c = collections.Counter(); where = {}
for f in sorted(glob.glob(d + "/src_*.txt")) + [d + "/tables.md", d + "/meta.txt"]:
    t = open(f, encoding="utf-8-sig").read()
    for ln_no, ln in enumerate(t.splitlines(), 1):
        for ch in ln:
            o = ord(ch)
            if o < 128 or 0x0C80 <= o <= 0x0CFF: continue
            c[ch] += 1; where.setdefault(ch, (f, ln_no))
out = []
for ch, n in c.most_common():
    out.append(f"U+{ord(ch):04X} {unicodedata.name(ch, '?')} x{n} first at {where[ch][0]}:{where[ch][1]}")
open("oddchars_out.txt", "w", encoding="utf-8").write("\n".join(out))
print(len(out), "distinct odd chars")
