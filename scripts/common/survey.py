import glob, os, re
dirs = ["parts", "parts2", "parts3", "parts4", "parts5", "parts6", "parts7", "parts8", "parts9", "parts10", "parts11", "parts12", "parts13",
        "parts14", "parts15", "parts16", "parts17a", "parts17b", "parts18", "parts19", "parts20", "parts21", "parts22", "parts23", "parts24", "parts25", "parts26"]
tot = 0
for d in dirs:
    if not os.path.isdir(d): print(d, "MISSING"); continue
    src = sorted(glob.glob(d + "/src_*.txt")); n = 0; kb = 0
    for f in src:
        t = open(f, encoding="utf-8-sig").read(); n += len(re.findall(r"(?m)^=== ", t)); kb += len(t.encode("utf-8")) // 1024
    q = glob.glob(d + "/q_*.md"); a = glob.glob(d + "/a_*.md")
    qn = sum(len(re.findall(r"\*\*Q\{\{[A-Z0-9]+\}\}\.\*\*", open(f, encoding="utf-8-sig").read())) for f in q)
    title = ""
    if os.path.exists(d + "/meta.txt"):
        title = open(d + "/meta.txt", encoding="utf-8-sig").read().splitlines()[0][:70]
    tb = os.path.exists(d + "/tables.md")
    print(f"{d:9s} src={len(src):2d} entries={n:4d} kb={kb:4d} | q_md={len(q):2d} q_entries={qn:4d} a_md={len(a):2d} tables={tb} | {title}")
    tot += max(n, qn)
print("TOTAL entries", tot)
