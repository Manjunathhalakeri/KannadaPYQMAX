import sys,re,glob
SP=sys.argv[1]
bad=0
for stem in ["94_f","99_a","99_b"]:
    src=open(f"{SP}/m13/src_{stem}.txt",encoding="utf-8").read().split("\n")
    out=[]
    for f in sorted(glob.glob(f"{SP}/k13/src_{stem}_[0-9][0-9].txt")):
        out+=open(f,encoding="utf-8").read().rstrip("\n").split("\n")+[""]
    src=[l for l in src]
    while src and src[-1]=="": src.pop()
    while out and out[-1]=="": out.pop()
    def cnt(L,p): return sum(1 for l in L if re.match(p,l))
    for p in [r"=== ",r"ANS: ",r"\([A-D]\) ",r"E: ",r"T: ",r"S: ",r"## ",r"$^"]:
        a,b=cnt(src,p),cnt(out,p)
        if a!=b: print(stem,"MISMATCH",p,a,b); bad=1
    print(stem,len(src),len(out))
    # headers identical
    sh=[l for l in src if l.startswith("=== ")]; oh=[l for l in out if l.startswith("=== ")]
    if sh!=oh: print("header mismatch"); bad=1
    # line-structure kinds
    def kinds(L): return [re.match(r"(=== |ANS: |\([A-D]\) |E: |T: |S: |## |$)",l).group(1) if re.match(r"(=== |ANS: |\([A-D]\) |E: |T: |S: |## |$)",l) else "stem" for l in L]
    if kinds(src)!=kinds(out): print("kind seq mismatch"); bad=1
    # ANS vs option
    opts={}
    for l in out:
        m=re.match(r"\(([A-D])\) (.*)",l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r"ANS: \(([A-D])\) (.*)",l)
        if m:
            if opts.get(m.group(1))!=m.group(2): print("ANS mismatch",l[:40]); bad=1
            opts={}
    # source ANS letters
    sl=[re.match(r"ANS: \((.)\)",l).group(1) for l in src if l.startswith("ANS: ")]
    ol=[re.match(r"ANS: \((.)\)",l).group(1) for l in out if l.startswith("ANS: ")]
    if sl!=ol: print("ANS letter mismatch"); bad=1
    # T labels
    for l in out:
        if l.startswith("T: "):
            labs=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",l)
            print(stem,labs,l.count(" || "))
    # bold count per line
    sb=[l.count("**") for l in src]; ob=[l.count("**") for l in out]
    for i,(a,b) in enumerate(zip(sb,ob)):
        if a!=b and src[i].startswith(("E:","T:","S:")): print("bold diff line",i+1,a,b)
    # single-letter bracket and em dash
    for i,l in enumerate(out):
        if re.search(r"\([A-D]\)",l) and not re.match(r"(\([A-D]\) |ANS: \([A-D]\) )",l): print("bad (X) at",i+1)
        if "—" in l: print("emdash",i+1)
print("bad",bad)
