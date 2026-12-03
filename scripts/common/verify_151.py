import re,glob,sys
SP=sys.argv[1]
for stem,n in (("src_151_c",5),("src_151_d",4)):
    src=open(f"{SP}/m15/{stem}.txt",encoding="utf-8").read().split("\n")
    fs=sorted(glob.glob(f"{SP}/k15/{stem}_*.txt"))
    print(stem,len(fs))
    k=[]
    for f in fs: k+=open(f,encoding="utf-8").read().split("\n")
    while k and k[-1]=="": k.pop()
    while src and src[-1]=="": src.pop()
    print("lines",len(src),len(k))
    for p in ["=== ","ANS: ","E: ","T: ","S: "]:
        print(repr(p),sum(l.startswith(p) for l in src),sum(l.startswith(p) for l in k))
    for l in "ABCD":
        print(l,sum(x.startswith(f"({l}) ") for x in src),sum(x.startswith(f"({l}) ") for x in k))
    # line-by-line structural
    bad=0
    for i,(a,b) in enumerate(zip(src,k)):
        if a.startswith("=== ") and a!=b: print("hdr diff",i+1);bad+=1
        for p in ["ANS: ","E: ","T: ","S: ","(A) ","(B) ","(C) ","(D) "]:
            if a.startswith(p)!=b.startswith(p): print("struct diff",i+1,p);bad+=1
        if a=="" and b!="": print("blank",i+1);bad+=1
        if a.startswith("T: "):
            la=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",a); lb=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",b)
            if la!=lb or a.count(" || ")!=b.count(" || "): print("T diff",i+1);bad+=1
        if a.count("**")!=b.count("**") and (a.count("**")%2==0 and b.count("**")%2): print("odd bold",i+1)
    # ANS vs option
    opts={}
    for i,l in enumerate(k):
        m=re.match(r"\(([A-D])\) (.*)",l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r"ANS: \(([A-D])\) (.*)",l)
        if m:
            if opts.get(m.group(1))!=m.group(2): print("ANS mismatch",i+1);bad+=1
            opts={}
    for i,l in enumerate(k):
        if "—" in l or "–" in l: print("dash",i+1)
        if not re.match(r"\([A-D]\) ",l) and re.search(r"\([A-D]\)",l) and not l.startswith("ANS") : print("capital paren",i+1)
        if re.search(r"\([A-D]\)",l) and l.startswith("ANS") and not re.match(r"ANS: \([A-D]\) ",l): print("ANS bad",i+1)
        if re.search(r"[0-9]",l) and re.search(r"[०-९೦-೯]",l): print("kn digits",i+1)
    print("bad",bad)

