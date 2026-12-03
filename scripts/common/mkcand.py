import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from loadq import load, cands, CH
def short(s, n): s = re.sub(r"\*\*|!!", "", s); return s if len(s) <= n else s[:n] + "..."
for ch, d in CH:
    e = load(d); c = cands(e)
    parts = [(ch, c)]
    if ch == "15":
        h = len(c) // 2; parts = [("15a", c[:h]), ("15b", c[h:])]
    for name, cc in parts:
        ids = sorted({i for p in cc for i in p[:2]})
        lines = ["# Chapter %s: candidate near-duplicate pairs (English). Position = order in the book (1 = first)." % ch, "", "## QUESTIONS"]
        for i in ids:
            x = e[i]
            lines.append("[%s] pos=%d tags=%s" % (x["id"], i + 1, short(x["tags"], 40)))
            lines.append("  Q: " + short(x["stem"], 420))
            for o in x["opts"]: lines.append("  " + short(o, 160))
            lines.append("  ANS: " + short(x["ans"], 160))
        lines += ["", "## PAIRS (earlier-id later-id, similarity scores whole/stem/answer)"]
        for i, j, a, b, cv in cc: lines.append("%s %s  %.2f/%.2f/%.2f" % (e[i]["id"], e[j]["id"], a, b, cv))
        open("dedup/cand_%s.txt" % name, "w", encoding="utf-8").write("\n".join(lines))
        print(name, len(cc), len(ids), sum(len(l) for l in lines))
