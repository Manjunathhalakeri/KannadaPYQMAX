import re, io, json, sys
sys.stdout.reconfigure(encoding="utf-8")
# vocabulary from the clean English sources
V = set()
for fn in ("raw_comp.jsonl", "raw_sel.jsonl"):
    for l in io.open(fn, encoding="utf-8"):
        r = json.loads(l)
        for tx in [r["stem"], r.get("expl", "")] + r["opts"]:
            V.update(w.lower() for w in re.findall(r"[A-Za-z]{2,}", tx))
JUNK = re.compile(r'Click Here|Exclusive|Join @|yct_hub|^\s*(UPSSSC\s*)?Computer\s*\d*\s*(YCT)?\s*$|^\s*\d{1,3}\s*(YCT)?\s*$|^\s*YCT\s*$')
def good(line):
    ws = re.findall(r"[A-Za-z]{2,}", line)
    if not ws: return not re.search(r'[^\x00-\x7f]', line) and len(line.strip()) <= 4 or bool(re.match(r'^\s*\(?[a-e]\)?\s*$', line)) or bool(re.match(r'^\s*\d+\s*[.)]', line))
    ok = sum(1 for w in ws if w.lower() in V)
    return ok >= 0.6 * len(ws)
for nm in sys.argv[1:]:
    t = io.open("txt_%s.txt" % nm, encoding="utf-8").read()
    out = []; dropped = 0; kept = 0
    for blk in re.split(r'=====PAGE (\d+)=====\n', t)[1:]:
        pass
    parts = re.split(r'=====PAGE (\d+)=====\n', t)
    for k in range(1, len(parts), 2):
        out.append("=====PAGE %s=====" % parts[k])
        for col in parts[k + 1].split("=====COL=====\n"):
            for ln in col.split("\n"):
                s = ln.strip()
                if not s or JUNK.search(s): continue
                if good(s): out.append(s); kept += 1
                else: dropped += 1
    io.open("txt_%s_c.txt" % nm, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(nm, "kept", kept, "dropped", dropped)
