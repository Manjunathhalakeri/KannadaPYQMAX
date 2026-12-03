import re,sys,glob,os
M=sys.argv[1];K=sys.argv[2]
def cnt(txt):
    L=txt.split("\n")
    return dict(h=sum(l.startswith("=== ") for l in L),ans=sum(l.startswith("ANS: ") for l in L),opt=sum(bool(re.match(r"^\([A-D]\) ",l)) for l in L),E=sum(l.startswith("E: ") for l in L),T=sum(l.startswith("T: ") for l in L),S=sum(l.startswith("S: ") for l in L),Q=len(re.findall(r"Q\{\{",txt)))
for st in "abc":
    s=open(f"{M}\\src_267_{st}.txt",encoding="utf8").read()
    ks=sorted(glob.glob(f"{K}\\src_267_{st}_*.txt"))
    k="\n".join(open(f,encoding="utf8").read().rstrip("\n")+"\n" for f in ks)
    print(st,len(ks),cnt(s),cnt(k))
    sl=s.split("\n");kl=k.split("\n")
    # header lines identical
    sh=[l for l in sl if l.startswith("=== ")];kh=[l for l in kl if l.startswith("=== ")]
    print(" headers equal",sh==kh)
    # line-by-line structure: prefix classes
    def cls(l):
        m=re.match(r"^(=== |ANS: |E: |T: |S: |\([A-D]\) |### )",l)
        return m.group(1) if m else ("blank" if l=="" else "x")
    sc=[cls(l) for l in sl if l!="" or True];kc=[cls(l) for l in kl]
    print(" structure equal",[c for c in sc if c!="blank"]==[c for c in kc if c!="blank"])
    # ANS equals option
    opts={}
    cur=None
    for l in kl:
        if l.startswith("=== "): opts={}
        m=re.match(r"^\(([A-D])\) (.*)$",l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r"^ANS: \(([A-D])\) (.*)$",l)
        if m and opts.get(m.group(1))!=m.group(2): print(" ANS mismatch",l[:60])
    # source letter equal
    sa=[re.match(r"ANS: \((.)\)",l).group(1) for l in sl if l.startswith("ANS: ")]
    ka=[re.match(r"ANS: \((.)\)",l).group(1) for l in kl if l.startswith("ANS: ")]
    print(" ans letters equal",sa==ka)
    # T labels
    def tl(l): return re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",l)+[" || "]*l.count(" || ")
    st_=[tl(l) for l in sl if l.startswith("T: ")];kt=[tl(l) for l in kl if l.startswith("T: ")]
    print(" T labels equal",st_==kt)
    # bold count per entry
    print(" bold pairs",s.count("**")//2,k.count("**")//2)
    print(" bad chars", ("—" in k), bool(re.search(r"\([A-D]\)",re.sub(r"(?m)^(\([A-D]\) |ANS: \([A-D]\) )","",k))), bool(re.search(r"[೦-೯]",k)))
