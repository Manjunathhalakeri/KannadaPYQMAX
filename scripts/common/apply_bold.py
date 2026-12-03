import re, glob, os
# reads parts17m/bold_*.txt ("ID | phrase ;; phrase") and wraps the phrases in ** inside the E: lines of parts17m/src_*.txt
want = {}
for f in sorted(glob.glob("parts17m/bold_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        if "|" not in ln: continue
        i, _, rest = ln.partition("|")
        ph = [p.strip().strip('"') for p in rest.split(";;") if p.strip()]
        want.setdefault(i.strip(), []).extend(ph[:3])
done = miss = skipped = ents = 0; misses = []
for src in sorted(glob.glob("parts17m/src_*.txt")):
    lines = open(src, encoding="utf-8-sig").read().split("\n"); cur = None; pending = []
    for n, ln in enumerate(lines):
        m = re.match(r"^=== (\S+) \| ", ln)
        if m:
            for p in pending: miss += 1; misses.append((cur, p))
            cur = m.group(1); pending = list(want.get(cur, []))
            if pending: ents += 1
            continue
        if not ln.startswith("E: "): continue
        for p in list(pending):
            if "**" in p or len(p) < 6: pending.remove(p); skipped += 1; continue
            pos = ln.find(p)
            if pos < 0: continue
            if ln[:pos].count("**") % 2 == 1 or "**" in ln[pos:pos + len(p)]:
                pending.remove(p); skipped += 1; continue   # already inside bold
            ln = ln[:pos] + "**" + p + "**" + ln[pos + len(p):]
            pending.remove(p); done += 1
        lines[n] = ln
    for p in pending: miss += 1; misses.append((cur, p))
    open(src, "w", encoding="utf-8").write("\n".join(lines))
print("entries with phrases", ents, "phrases bolded", done, "already bold/skipped", skipped, "not found", miss)
for i, p in misses[:12]: print("  not found:", i, "|", p[:70])
