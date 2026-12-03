import re, sys
d = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\book\H23"
src = open(d + r"\src_H23.txt", encoding="utf-8").read()
ids = set(re.findall(r"^=== (H\d+)", src, re.M))
p = d + r"\extras_tb.md"
txt = open(p, encoding="utf-8").read()
drop = set(sys.argv[1:])
blocks = re.split(r"(?m)^(?=## after=)", txt)
keep = [b for b in blocks if b.strip() and not any(b.startswith("## after=" + g + "\n") for g in drop)]
txt = "\n".join(b.strip() + "\n" for b in keep)
open(p, "w", encoding="utf-8").write(txt)
seen = set(); nt = nm = 0; errs = []
for b in keep:
    lines = b.strip().split("\n")
    g = lines[0][len("## after="):].strip()
    if g not in ids: errs.append("missing " + g)
    if g in seen: errs.append("dup " + g)
    seen.add(g)
    if not lines[1].startswith("### "): errs.append("no title " + g)
    if "\u2014" in b or "\u2013" in b: errs.append("dash " + g)
    if lines[2].startswith("@mindmap"):
        nm += 1
        br = [l for l in lines[3:] if l.strip()]
        if not 3 <= len(br) <= 6: errs.append("branches %s %d" % (g, len(br)))
        if "|" in b: errs.append("pipe " + g)
        for l in br:
            if not l.startswith("- ") or ":" not in l: errs.append("bad branch " + g + " " + l); continue
            lab, leaves = l[2:].split(":", 1)
            if len(lab.split()) > 4: errs.append("label " + g + " " + lab)
            lv = [x.strip() for x in leaves.split(";")]
            if not 1 <= len(lv) <= 4: errs.append("leafcount " + g)
            for x in lv:
                if len(x.split()) > 7: errs.append("leaf>7 %s [%s]" % (g, x))
    else:
        nt += 1
        rows = [l for l in lines[2:] if l.startswith("|")]
        cols = rows[0].count("|") - 1
        if not 2 <= cols <= 4: errs.append("cols " + g)
        if rows[1].replace("|", "").replace("-", "").strip(): errs.append("sep " + g)
        body = rows[2:]
        if not 3 <= len(body) <= 9: errs.append("rows %s %d" % (g, len(body)))
        for r in body:
            if r.count("|") - 1 != cols: errs.append("colmismatch " + g)
print("tables", nt, "mindmaps", nm)
print("\n".join(errs) or "OK")
