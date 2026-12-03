import re, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dups import parse, toks, jac
def load_md(d):
    qt = "".join(open(f, encoding="utf-8-sig").read() for f in sorted(glob.glob(os.path.join(d, "q_*.md"))))
    at = "".join(open(f, encoding="utf-8-sig").read() for f in sorted(glob.glob(os.path.join(d, "a_*.md")))) + "".join(open(f, encoding="utf-8-sig").read() for f in sorted(glob.glob(os.path.join(d, "ax_*.md"))))
    ents = {}; order = []; cur = None
    for line in qt.splitlines():
        m = re.match(r"\*\*Q\{\{([A-Z0-9]+)\}\}\.\*\*\s*(.*)$", line)
        if m:
            tm = re.search(r"\*\*\[(.+?)\]\*\*\s*$", m.group(2)); rest = m.group(2)
            stem = rest[:tm.start()].strip() if tm else rest.strip()
            ents[m.group(1)] = dict(id=m.group(1), tags=tm.group(1) if tm else "", stem=stem, opts=[], ans="")
            order.append(m.group(1)); cur = m.group(1); continue
        if cur and re.match(r"^\([A-D]\)", line.strip()): ents[cur]["opts"].append(line.strip())
        elif cur and line.strip() and not line.startswith("#"): ents[cur]["stem"] += " " + line.strip()
    for m in re.finditer(r"\*\*Q\{\{([A-Z0-9]+)\}\}\. Correct Answer: \(([A-D])\)\s*(.*?)\*\*", at):
        if m.group(1) in ents: ents[m.group(1)]["ans"] = "(%s) %s" % (m.group(2), m.group(3))
    return [ents[i] for i in order]
def load(d):
    return parse(d) if glob.glob(os.path.join(d, "src_*.txt")) else load_md(d)
CH = [("%02d" % n, "m%02d" % n) for n in range(1, 27) if n != 17] + [("17b", "m17b"), ("17a", "parts17m")]
def cands(e):
    T = [toks(x["stem"] + " " + " ".join(x["opts"])) for x in e]; S = [toks(x["stem"]) for x in e]; A = [toks(x["ans"]) for x in e]
    out = []
    for i in range(len(e)):
        for j in range(i + 1, len(e)):
            a = jac(T[i], T[j]); b = jac(S[i], S[j]); c = jac(A[i], A[j])
            if a >= 0.5 or b >= 0.55 or (c >= 0.7 and b >= 0.35): out.append((i, j, a, b, c))
    return out
if __name__ == "__main__":
    tot = 0
    for ch, d in CH:
        e = load(d); c = cands(e); tot += len(c); print(ch, d, len(e), len(c))
    print("total", tot)
