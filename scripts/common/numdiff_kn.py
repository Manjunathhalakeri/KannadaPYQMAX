import re, glob, collections
def ents(globpat):
    d = {}
    for f in sorted(glob.glob(globpat)):
        for m in re.finditer(r"(?ms)^=== (\S+) \| .*?\n(.*?)(?=^===|^#|\Z)", open(f, encoding="utf-8-sig").read()):
            d[m.group(1)] = m.group(2)
    return d
en = ents("parts17a/src_*.txt"); kn = ents("parts17k/src_*.txt")
out = []
for i in en:
    a = collections.Counter(re.findall(r"\d+", en[i])); b = collections.Counter(re.findall(r"\d+", kn[i]))
    if a != b:
        only_en = dict(a - b); only_kn = dict(b - a)
        ctx = []
        for n in only_kn:
            for m in re.finditer(r".{0,40}(?<!\d)" + n + r"(?!\d).{0,25}", kn[i]):
                ctx.append(m.group(0).replace("\n", " ")); break
        for n in only_en:
            for m in re.finditer(r".{0,40}(?<!\d)" + n + r"(?!\d).{0,25}", en[i]):
                ctx.append("EN: " + m.group(0).replace("\n", " ")); break
        out.append(f"{i}: only EN {only_en} | only KN {only_kn}\n   " + "\n   ".join(ctx))
open("numdiff_out.txt", "w", encoding="utf-8").write("\n".join(out))
print(len(out))
