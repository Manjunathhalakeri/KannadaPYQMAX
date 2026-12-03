import re, os
d = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\au"
out = os.path.join(d, "out_H11_09.txt")
txt = open(out, encoding="utf-8").read()
for n in (2, 3, 4):
    p = os.path.join(d, f"part_H11_09_{n}.txt")
    if os.path.exists(p):
        txt = txt.rstrip("\n") + "\n\n" + open(p, encoding="utf-8").read().strip("\n") + "\n"
        os.remove(p)
open(out, "w", encoding="utf-8").write(txt)
inp = open(os.path.join(d, "in_H11_09.txt"), encoding="utf-8").read()
ingids = re.findall(r"^=== (\S+)", inp, re.M)
outgids = re.findall(r"^=== (\S+)", txt, re.M)
print("in", len(ingids), "out", len(outgids), "missing", [g for g in ingids if g not in outgids], "order ok", [g for g in ingids if g in outgids] == outgids)
for block in re.split(r"\n\s*\n(?==== )", txt.strip()):
    lines = block.split("\n")
    gid = lines[0].split()[1]
    opts = {}
    for l in lines:
        m = re.match(r"^\(([A-E])\) (.*)$", l)
        if m: opts[m.group(1)] = m.group(2)
    ans = [l for l in lines if l.startswith("ANS: ")]
    es = [l for l in lines if l.startswith("E: ")]
    prob = []
    if len(opts) not in (4, 5): prob.append(f"opts={len(opts)}")
    if len(ans) != 1: prob.append("ans count")
    else:
        m = re.match(r"ANS: \(([A-E])\) (.*)$", ans[0])
        if not m or opts.get(m.group(1)) != m.group(2): prob.append("ans mismatch")
    if not es: prob.append("no E")
    for l in lines:
        if re.match(r"^\([A-E]\) ", l) or l.startswith("ANS: "): continue
        if re.search(r"\([A-Z]\)", l): prob.append("cap bracket: " + l[:40])
        if l.startswith("T: "):
            for part in l[3:].split(" || "):
                if part.startswith("**Mnemonic:**") and "|" in part: prob.append("pipe in mnemonic")
                if not re.match(r"\*\*(Mnemonic|Elimination|Special point):\*\*", part): prob.append("bad T label")
    if prob: print(gid, ascii(prob))
print("done")
