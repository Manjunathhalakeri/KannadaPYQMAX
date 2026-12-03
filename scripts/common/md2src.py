import re, sys, os, glob
# converts an old-format chapter folder (q_*.md, a_*.md, ax_*.md, points_*.md, extra_*.md) into src_*.txt grammar
src_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
rd = lambda p: open(p, encoding="utf-8-sig").read()
lst = lambda pre: sorted(glob.glob(os.path.join(src_dir, pre + "*.md")))
atext = "".join(rd(p) for p in lst("a_")) + "".join(rd(p) for p in lst("ax_"))
ptext = "".join(rd(p) for p in lst("points_"))
def norm_tags(tags):
    out = []
    for t in [x.strip() for x in tags.split("/")]:
        if t in ("PW OnlyIAS Model", "Arihant GS") or t.startswith("Probable"): t = "Model"
        elif t == "SSC (Pinnacle)": t = "SSC"
        elif t == "Brahmastra (KPSC)": t = "KPSC"
        if t and t not in out: out.append(t)
    if len(out) > 1 and "Model" in out: out.remove("Model")
    return " / ".join(out) if out else "Model"
ans = {}
for b in re.split(r"(?m)^(?=\*\*Q\{\{[A-Z0-9]+\}\}\. Correct Answer)", atext):
    m = re.match(r"\*\*Q\{\{([A-Z0-9]+)\}\}\. Correct Answer: \(([A-D])\)\s*(.*?)\*\*\s*\n", b)
    if not m: continue
    body = b[m.end():]
    def grab(label):
        mm = re.search(r"\*\*" + re.escape(label) + r":\*\*\s*(.*?)(?=\n\*\*[A-Z][^*]+:\*\*|\n#{2,3} |\Z)", body, re.S)
        return mm.group(1).strip() if mm else ""
    ans[m.group(1)] = {"letter": m.group(2), "atxt": m.group(3).strip(), "core": grab("Core Concept (Deep Dive)"), "elim": grab("Option Elimination & Logic Trick")}
points = {}
for sec in re.split(r"(?m)^## ", ptext):
    sec = sec.strip()
    if not sec: continue
    qid, _, rest = sec.partition("\n"); imp, sp = [], []; target = imp
    for ln in rest.splitlines():
        if ln.strip() == "SP:": target = sp; continue
        if ln.startswith("- "): target.append(ln[2:].strip())
    points[qid.strip()] = (imp, sp)
extra = {}
for p in lst("extra_"):
    for sec in re.split(r"(?m)^## ", rd(p)):
        sec = sec.strip()
        if not sec: continue
        qid, _, rest = sec.partition("\n")
        extra[qid.strip()] = [x.strip() for x in re.split(r"\n\s*\n", rest) if x.strip()]
one = lambda s: re.sub(r"\s*\n\s*", " ", s).strip()
total = 0; noans = []
for qf in lst("q_"):
    stem_name = os.path.basename(qf)[2:-3]
    out = []; cur = None
    def flush():
        global cur, total
        if not cur: return
        i = cur["id"]; a = ans.get(i)
        out.append(f"=== {i} | {norm_tags(cur['tags'])}")
        out.append(cur["stem"])
        opts = []
        for ln in cur["lines"]:
            if re.match(r"^\([A-D]\)\s", ln):
                for part in re.split(r"\s+(?=\([A-D]\)\s)", ln):
                    if part.strip(): opts.append(part.strip())
            else:
                if opts: out.extend(opts); opts = []
                out.append(ln)
        out.extend(opts)
        if a:
            optmap = {}
            for o in out[::-1]:
                mo = re.match(r"^\(([A-D])\)\s+(.*)$", o)
                if mo: optmap.setdefault(mo.group(1), mo.group(2))
                if o.startswith("=== "): break
            out.append(f"ANS: ({a['letter']}) {optmap.get(a['letter'], a['atxt'])}")
            for para in [x for x in re.split(r"\n\s*\n", a["core"]) if x.strip()] + extra.get(i, []):
                out.append("E: " + one(para))
            if a["elim"]: out.append("T: " + one(a["elim"]))
            else: out.append("T: -")
        else: noans.append(i)
        imp, sp = points.get(i, ([], []))
        for x in imp: out.append("I: " + one(x))
        for x in sp: out.append("S: " + one(x))
        out.append(""); total += 1; cur = None
    for line in rd(qf).splitlines():
        if line.startswith("### ") or line.startswith("## "):
            flush(); out.append(line.strip()); out.append(""); continue
        m = re.match(r"\*\*Q\{\{([A-Z0-9]+)\}\}\.\*\*\s*(.*)$", line)
        if m:
            flush(); rest = m.group(2); tm = re.search(r"\*\*\[(.+?)\]\*\*\s*$", rest)
            cur = {"id": m.group(1), "tags": tm.group(1) if tm else "Model", "stem": (rest[:tm.start()] if tm else rest).strip(), "lines": []}
            continue
        if cur and line.strip(): cur["lines"].append(line.strip())
    flush()
    open(os.path.join(out_dir, f"src_{stem_name}.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
for f in ("tables.md", "meta.txt"):
    if os.path.exists(os.path.join(src_dir, f)):
        open(os.path.join(out_dir, f), "w", encoding="utf-8").write(rd(os.path.join(src_dir, f)))
print("entries", total, "without answer", noans, "files", len(lst("q_")))
