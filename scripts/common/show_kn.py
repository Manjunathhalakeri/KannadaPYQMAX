import re, glob, sys
ids = sys.argv[1:]
def ents(globpat):
    d = {}
    for f in sorted(glob.glob(globpat)):
        for m in re.finditer(r"(?ms)^=== (\S+) \| .*?\n(.*?)(?=^===|^#|\Z)", open(f, encoding="utf-8-sig").read()):
            d[m.group(1)] = (f, m.group(2).strip())
    return d
en = ents("parts17a/src_*.txt"); kn = ents("parts17k/src_*.txt")
out = []
for i in ids:
    out.append(f"##### {i}  EN ({en[i][0]})\n{en[i][1]}\n----- KN ({kn[i][0]})\n{kn[i][1]}\n")
open("show_kn_out.txt", "w", encoding="utf-8").write("\n".join(out))
print("written")
