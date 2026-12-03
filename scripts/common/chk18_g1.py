import re,sys
SP=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
for stem in ["181_a","181_b","182_a"]:
    src=open(SP+r"\parts18\src_%s.txt"%stem,encoding="utf8").read()
    ents={}
    cur=None
    for l in src.splitlines():
        m=re.match(r"=== (\S+) \|",l)
        if m: cur=m.group(1); ents[cur]=[]; continue
        if cur and l.startswith("E:"): ents[cur].append(l[2:].strip())
    ids=list(ents)
    tips=open(SP+r"\m18\tips_%s.txt"%stem,encoding="utf8").read().splitlines()
    tid=[t.split(" | ")[0].strip() for t in tips]
    print(stem,len(ids),set(ids)-set(tid),[t for t in tid if t not in ids])
    for t in tips:
        if "—" in t or re.search(r"\([A-D]\)",t): print("BAD",t)
        if t.count("|")>2 and not t.endswith("|"): print("PIPE",t)
    for b in open(SP+r"\m18\bold_%s.txt"%stem,encoding="utf8").read().splitlines():
        i,rest=b.split(" | ",1)
        for ph in rest.split(" ;; "):
            n=len(ph.split())
            ok=False
            for e in ents[i]:
                p=e.find(ph)
                if p>=0:
                    ok=True
                    # check inside bold
                    pre=e[:p]
                    if pre.count("**")%2==1 or "**" in ph: ok=False
            if not ok or n<3 or n>14: print("BADBOLD",i,n,ph)
