import sys, re
# usage: ctx.py file line pattern  -> prints the sentence(s) around the pattern on that line
f, n, pat = sys.argv[1], int(sys.argv[2]), sys.argv[3]
ln = open(f, encoding="utf-8-sig").read().split("\n")[n - 1]
for m in re.finditer(pat, ln):
    s = max(0, m.start() - 260); e = min(len(ln), m.end() + 260)
    open("ctx_out.txt", "a", encoding="utf-8").write(f"{f}:{n} [{ln[:3]}] ...{ln[s:e]}...\n\n")
