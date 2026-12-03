import sys, re
f = sys.argv[1]; out = []
lines = open(f, encoding="utf-8-sig").read().split("\n")
for n in map(int, sys.argv[2:]):
    ln = lines[n - 1]
    for m in re.finditer(r"Bihar|65\(3\)", ln):
        out.append(f"{n}: ...{ln[max(0, m.start() - 160):m.end() + 120]}...")
open("ctx_out.txt", "w", encoding="utf-8").write("\n\n".join(out))
