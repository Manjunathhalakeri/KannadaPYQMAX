import re,glob,sys,os
SP=sys.argv[1]
stems=["93_b","93_c","94_a","94_b","94_c","94_d","94_e"]
tot=0
for s in stems:
    src=open(f"{SP}/m13/src_{s}.txt",encoding="utf-8").read().split("\n")
    files=sorted(f for f in glob.glob(f"{SP}/k13/src_{s}_*.txt") if re.fullmatch(rf"src_{s}_\d\d\.txt",os.path.basename(f)))
    kn=[]
    for i,f in enumerate(files):
        t=open(f,encoding="utf-8").read()
        assert t.endswith("\n") and not t.endswith("\n\n"),f
        kn+=t[:-1].split("\n")
        if i<len(files)-1: kn.append("")
    if src[-1]=="": src=src[:-1]
    errs=[]
    if len(src)!=len(kn): errs.append(f"linecount {len(src)} vs {len(kn)}")
    n=0
    for a,b in zip(src,kn):
        if a.startswith("=== "):
            n+=1
            if a!=b: errs.append("header "+a)
        elif a=="":
            if b!="": errs.append("blank mismatch")
        elif re.match(r"^\([A-D]\) ",a):
            if b[:4]!=a[:4]: errs.append("opt "+b[:20])
        elif a.startswith(("ANS: (","E: ","S: ","T: ","### ","## ")):
            p=a.split(" ")[0] if not a.startswith("ANS") else "ANS: ("+a[6]
            if not b.startswith(p if not a.startswith("ANS") else "ANS: ("+a[6]+")"): errs.append("prefix "+b[:20])
            if a.startswith("T: "):
                la=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",a); lb=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",b)
                if la!=lb or a.count(" || ")!=b.count(" || "): errs.append("Tlabels "+b[:30])
        if a.count("**")!=b.count("**") and not a.startswith("==="): errs.append(f"bold {a.count('**')} vs {b.count('**')}: {b[:30]}")
        if a.count("!!")!=b.count("!!"): errs.append("!! mismatch "+b[:30])
        if re.findall(r"Q\{\{[^}]*\}\}",a)!=re.findall(r"Q\{\{[^}]*\}\}",b): errs.append("Qref")
        if "\u2014" in b or "\u2013" in b: errs.append("dash")
        if re.search(r"[\u0CE6-\u0CEF]",b): errs.append("kn digit")
        if re.search(r"\([A-D]\)",b) and not (re.match(r"^\([A-D]\) ",b) or b.startswith("ANS: (") or b.startswith("ಪ್ರತಿಪಾದನೆ (A):")): errs.append("stray (X) "+b[:40])
        if re.search(r"\([A-D]\)",b) and b.startswith(("E:","T:","S:")): errs.append("stray (X) in E/T/S")
    # ANS vs options
    opts={}
    for b in kn:
        m=re.match(r"^\(([A-D])\) (.*)$",b)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r"^ANS: \(([A-D])\) (.*)$",b)
        if m:
            if opts.get(m.group(1))!=m.group(2): errs.append("ANS!=opt "+b[:40])
            opts={}
        if re.match(r"^=== ",b): opts={}
    # option line count
    for pat in [r"^=== ",r"^ANS: ",r"^\([A-D]\) ",r"^E: ",r"^T: ",r"^S: "]:
        ca=sum(1 for x in src if re.match(pat,x)); cb=sum(1 for x in kn if re.match(pat,x))
        if ca!=cb: errs.append(f"count {pat} {ca} vs {cb}")
    tot+=n
    print(s,files and len(files),"entries",n,"errors:",errs[:10])
print("total",tot)
