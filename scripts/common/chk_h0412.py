import re,io
t=io.open(r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\au\out_H04_12.txt",encoding="utf-8").read()
ents=[e for e in re.split(r"(?m)^(?==== )",t) if e.strip()]
print("entries",len(ents))
for e in ents:
    L=e.strip().split("\n"); g=L[0]
    opts={m.group(1):m.group(2) for l in L for m in [re.match(r"^\(([A-E])\) (.*)$",l)] if m}
    ans=[l for l in L if l.startswith("ANS: ")]
    ok=len(opts) in (4,5) and len(ans)==1
    if ans:
        m=re.match(r"ANS: \(([A-E])\) (.*)$",ans[0]); ok=ok and m and opts.get(m.group(1))==m.group(2)
    ok=ok and any(l.startswith("E: ") for l in L)
    for l in L:
        if re.match(r"^(\([A-E]\) |ANS: )",l): continue
        if re.search(r"\([A-Z]\)",l): ok=False; print("capbr",g,l[:40])
        if l.startswith("T: "):
            for part in l[3:].split(" || "):
                if part.startswith("**Mnemonic:**") and "|" in part: ok=False
    print(g[:12], "OK" if ok else "FAIL")
