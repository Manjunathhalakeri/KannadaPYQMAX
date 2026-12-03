import re,sys,glob
SP=sys.argv[1]
def parse(txt):
    ents=[];cur=None
    for ln in txt.split("\n"):
        if ln.startswith("=== "):
            cur={"h":ln,"lines":[]};ents.append(cur)
        elif cur is not None: cur["lines"].append(ln)
    return ents
for stem in ["43_b","43_c","43_d","43_e"]:
    src=open(f"{SP}/m07/src_{stem}.txt",encoding="utf-8").read()
    kn="".join(open(f,encoding="utf-8").read() for f in sorted(glob.glob(f"{SP}/k07/src_{stem}_*.txt")))
    a=parse(src);b=parse(kn)
    print(stem,len(a),len(b))
    if [x["h"] for x in a]!=[x["h"] for x in b]: print(" HEADER MISMATCH")
    for x,y in zip(a,b):
        def cnt(e):
            L=[l for l in e["lines"] if l.strip()]
            return (sum(1 for l in L if re.match(r"\([A-E]\) ",l)),sum(1 for l in L if l.startswith("ANS: ")),sum(1 for l in L if l.startswith("E: ")),sum(1 for l in L if l.startswith("T: ")),sum(1 for l in L if l.startswith("S: ")),len(L))
        if cnt(x)!=cnt(y): print(" COUNT",x["h"],cnt(x),cnt(y))
        opts={}
        for l in y["lines"]:
            m=re.match(r"\(([A-E])\) (.*)",l)
            if m: opts[m.group(1)]=m.group(2)
        for l in y["lines"]:
            if l.startswith("ANS: "):
                m=re.match(r"ANS: \(([A-E])\) (.*)",l)
                if not m or opts.get(m.group(1))!=m.group(2): print(" ANS mismatch",y["h"])
        for l in y["lines"]:
            if l.startswith("T: "):
                ta=[t for t in re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",l)]
                tsrc=[t for e in [x] for ll in e["lines"] if ll.startswith("T: ") for t in re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",ll)]
                if ta!=tsrc or l.count(" || ")!=[ll for ll in x["lines"] if ll.startswith("T: ")][0].count(" || "): print(" T mismatch",y["h"])
        # bold parity, Q refs, stray (A)
        for l in y["lines"]:
            if l.count("**")%2: print(" bold odd",y["h"])
            if re.search(r"(?<!^)\([A-D]\)",l) and not re.match(r"\([A-D]\) ",l) and not l.startswith("ANS"): print(" stray",y["h"],l[:40])
        if "—" in "".join(y["lines"]): print(" emdash",y["h"])
