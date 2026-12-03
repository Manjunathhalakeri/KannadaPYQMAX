import json, os, sys, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); os.makedirs("st", exist_ok=True)
ch = sys.argv[1]
rs = [json.loads(l) for l in open("chap/%s.jsonl" % ch, encoding="utf-8")]
def line(r):
    s = r["stem"].replace("\n", " / ")[:150]
    o = "; ".join(("(%s) %s" % ("abcde"[i], t[:32])) for i, t in enumerate(r["opts"][:4]))
    return "%s | %s | %s | %s" % (r["gid"], r["lang"], s, o)
open("st/in_%s.txt" % ch, "w", encoding="utf-8").write("\n".join(line(r) for r in rs) + "\n")
print(ch, len(rs))
