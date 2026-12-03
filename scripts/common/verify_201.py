import re,sys,glob,os; sys.stdout.reconfigure(encoding="ascii",errors="backslashreplace")
SP=sys.argv[1]
def parse(txt):
    ents=[];cur=None;head=None
    for ln in txt.split("\n"):
        if ln.startswith("=== "):
            cur=[ln];ents.append(cur)
        elif cur is not None:
            cur.append(ln)
        else:
            if ln.strip(): head=ln
    return head,ents
tot=0
for stem in ("201_a","201_b"):
    src=open(f"{SP}\\m20\\src_{stem}.txt",encoding="utf-8").read()
    chunks=sorted(glob.glob(f"{SP}\\k20\\src_{stem}_[0-9][0-9].txt"))
    kn="\n".join(open(c,encoding="utf-8").read().rstrip("\n")+"\n" for c in chunks)
    sh,se=parse(src); kh,ke=parse(kn)
    print(stem,len(chunks),"chunks",len(se),len(ke),"entries")
    assert len(se)==len(ke)
    for a,b in zip(se,ke):
        a=[x for x in a if x.strip()]; b=[x for x in b if x.strip()]
        if a[0]!=b[0]: print("HEADER DIFF",a[0],b[0])
        def kinds(L):
            out=[]
            for x in L[1:]:
                if re.match(r"\([A-D]\) ",x): out.append(x[:3])
                elif x.startswith(("ANS: ","E: ","S: ","T: ")): out.append(x[:2])
                else: out.append("s")
            return out
        ka,kb=kinds(a),kinds(b)
        if ka!=kb: print("STRUCT DIFF",a[0][:12],ka,kb)
        opts={x[:3]:x[4:] for x in b if re.match(r"\([A-D]\) ",x)}
        for x in b:
            if x.startswith("ANS: "):
                m=re.match(r"ANS: \(([A-D])\) (.*)$",x)
                if not m or opts.get(f"({m.group(1)})")!=m.group(2): print("ANS MISMATCH",b[0][:12])
                sa=[y for y in a if y.startswith("ANS: ")][0]
                if sa[5:8]!=x[5:8]: print("ANS LETTER",b[0][:12])
        # T labels
        ta=[y for y in a if y.startswith("T: ")]; tb=[y for y in b if y.startswith("T: ")]
        if ta:
            la=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*| \|\| ",ta[0]); lb=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*| \|\| ",tb[0])
            if la!=lb: print("T LABEL",b[0][:12])
        # bold parity
        for x in b:
            if x.count("**")%2: print("BOLD ODD",b[0][:12],x[:40])
        # bold counts E/S/T
        ca=sum(x.count("**") for x in a); cb=sum(x.count("**") for x in b)
        if ca!=cb: print("BOLD COUNT",b[0][:12],ca,cb)
        da=sum(x.count("!!") for x in a); db=sum(x.count("!!") for x in b)
        if da!=db: print("!! COUNT",b[0][:12],da,db)
        ra=re.findall(r"Q\{\{.*?\}\}",' '.join(a)); rb=re.findall(r"Q\{\{.*?\}\}",' '.join(b))
        if ra!=rb: print("QREF",b[0][:12])
    if sh and kh is None: print("heading missing")
    print("heading:",kh)
    txt=kn
    for bad in ["—","–"]:
        if bad in txt: print("DASH",bad)
    if re.search(r"[೦-೯]",txt): print("KANNADA DIGITS")
    for m in re.finditer(r"\((?:[A-D])\)",txt):
        pass
    # (X) outside option/ANS lines
    for ln in txt.split("\n"):
        if re.search(r"\([A-D]\)",ln) and not re.match(r"(\([A-D]\) |ANS: )",ln): print("STRAY",ln[:60])
        if re.search(r"\([A-D]\) ",ln) and re.match(r"ANS: ",ln) is None and not ln.startswith("("): print("STRAY2",ln[:60])
    print("counts", txt.count("=== "), txt.count("\nANS: "), len(re.findall(r"^\([A-D]\) ",txt,re.M)), len(re.findall(r"^E: ",txt,re.M)),len(re.findall(r"^T: ",txt,re.M)),len(re.findall(r"^S: ",txt,re.M)))
    print("src   ", src.count("=== "), src.count("\nANS: "), len(re.findall(r"^\([A-D]\) ",src,re.M)), len(re.findall(r"^E: ",src,re.M)),len(re.findall(r"^T: ",src,re.M)),len(re.findall(r"^S: ",src,re.M)))
