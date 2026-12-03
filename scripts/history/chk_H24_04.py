import re, sys
p = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\au\out_H24_04.txt"
t = open(p, encoding="utf-8").read()
blocks = [b for b in re.split(r"\n(?==== )", t.strip()) if b.strip()]
print("entries", len(blocks), "headers", t.count("\n=== ") + (1 if t.startswith("=== ") else 0))
for b in blocks:
    lines = b.split("\n")
    gid = lines[0]
    opts = {}
    for l in lines:
        m = re.match(r"^\(([A-E])\) (.*)$", l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith("ANS: ")]
    es = [l for l in lines if l.startswith("E: ")]
    errs = []
    if len(opts) not in (4, 5): errs.append("opts %d" % len(opts))
    if len(ans) != 1: errs.append("ans count")
    else:
        m = re.match(r"^ANS: \(([A-E])\) (.*)$", ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): errs.append("ans mismatch")
    if not es: errs.append("no E")
    for l in lines:
        if re.match(r"^\([A-E]\) ", l) or l.startswith("ANS: "): continue
        if l.startswith("ಪ್ರತಿಪಾದನೆ (A)") or l.startswith("ಕಾರಣ (R)") or "ಪ್ರತಿಪಾದನೆ (A) ಮತ್ತು" in l: continue
        if re.search(r"\([A-Z]\)", l): errs.append("capbracket: " + l[:40])
        if l.startswith("T: "):
            for part in l[3:].split(" || "):
                if "|" in part: errs.append("pipe in T")
    if errs: print(gid, errs)
print("done")
