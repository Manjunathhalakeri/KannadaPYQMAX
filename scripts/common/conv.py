import re, sys, os, glob
# usage: conv.py <parts_dir>   -- converts src_*.txt into q_*.md, a_*.md, points_*.md (same stem)
parts = sys.argv[1]
for src in sorted(glob.glob(os.path.join(parts, "src_*.txt"))):
    stem = os.path.basename(src)[4:-4]
    q, a, p = [], [], []
    cur = None
    def flush():
        global cur
        if not cur: return
        c = cur
        q.append(f"**Q{{{{{c['id']}}}}}.** {c['stem']} **[{c['tags']}]**\n" + "".join(l + "\n" for l in c["body"]) + "\n")
        if c["ans"]:
            e = "\n\n".join(c["e"]).strip()
            a.append(f"**Q{{{{{c['id']}}}}}. Correct Answer: {c['ans']}**\n**Core Concept (Deep Dive):** {e}\n**Option Elimination & Logic Trick:** {c['t'].strip()}\n\n")
        if c["i"] or c["s"]:
            blk = f"## {c['id']}\n" + "".join(f"- {x}\n" for x in c["i"])
            if c["s"]:
                blk += "SP:\n" + "".join(f"- {x}\n" for x in c["s"])
            p.append(blk + "\n")
        cur = None
    mode = None
    for raw in open(src, encoding="utf-8-sig").read().splitlines():
        line = raw.rstrip()
        if line.startswith("### ") or line.startswith("## "):
            flush(); q.append(line + "\n\n"); a.append(line + "\n\n"); mode = None; cur = None; continue
        m = re.match(r"^=== (\S+) \| (.*)$", line)
        if m:
            flush()
            cur = {"id": m.group(1), "tags": m.group(2).strip(), "stem": "", "body": [], "ans": "", "e": [], "t": "", "i": [], "s": []}
            mode = "stem"; continue
        if cur is None: continue
        if line.startswith("ANS: "): cur["ans"] = line[5:].strip(); mode = "ans"; continue
        if line.startswith("E: "): cur["e"].append(line[3:].strip()); mode = "e"; continue
        if line.startswith("T: "): cur["t"] = line[3:].strip(); mode = "t"; continue
        if line.startswith("I: "): cur["i"].append(line[3:].strip()); mode = "i"; continue
        if line.startswith("S: "): cur["s"].append(line[3:].strip()); mode = "s"; continue
        if not line.strip(): continue
        if mode == "stem":
            cur["stem"] = line.strip(); mode = "body"
        elif mode == "body":
            cur["body"].append(line.strip())
        elif mode == "e":
            cur["e"].append(line.strip())
        elif mode == "t":
            cur["t"] += " " + line.strip()
        elif mode == "i":
            cur["i"].append(line.strip())
        elif mode == "s":
            cur["s"].append(line.strip())
    flush()
    open(os.path.join(parts, f"q_{stem}.md"), "w", encoding="utf-8").write("".join(q))
    open(os.path.join(parts, f"a_{stem}.md"), "w", encoding="utf-8").write("".join(a))
    open(os.path.join(parts, f"points_{stem}.md"), "w", encoding="utf-8").write("".join(p))
    print(stem, "entries", len(re.findall(r"^\*\*Q\{\{", "".join(q), re.M)), "answers", len(a), "points", len(p))
