import sys,glob,re
SP=sys.argv[1]; stem=sys.argv[2]
src=open(f"{SP}/m05/src_{stem}.txt",encoding="utf-8").read().split("\n")
kn=[]
for f in sorted(glob.glob(f"{SP}/k05/src_{stem}_*.txt")):
    kn+=open(f,encoding="utf-8").read().split("\n")
def cnt(L):
    return dict(hdr=sum(l.startswith("=== ") for l in L),ans=sum(l.startswith("ANS: ") for l in L),opt=sum(bool(re.match(r"\([A-D]\) ",l)) for l in L),E=sum(l.startswith("E: ") for l in L),T=sum(l.startswith("T: ") for l in L),S=sum(l.startswith("S: ") for l in L),h=sum(l.startswith("#") for l in L))
print(cnt(src));print(cnt(kn))
# header identity
hs=[l for l in src if l.startswith("=== ")]; hk=[l for l in kn if l.startswith("=== ")]
print("hdr same",hs==hk)
# per entry check
def entries(L):
    out=[];cur=None
    for l in L:
        if l.startswith("=== "): cur=[l];out.append(cur)
        elif cur is not None: cur.append(l)
    return out
es,ek=entries(src),entries(kn)
for a,b in zip(es,ek):
    # line count & prefix pattern
    def pat(e): return [re.match(r"(\([A-D]\) |ANS: \([A-D]\)|E: |T: |S: |=== )",l).group(1)[:6] if re.match(r"(\([A-D]\) |ANS: \([A-D]\)|E: |T: |S: |=== )",l) else "." for l in e]
    if pat(a)!=pat(b): print("PATTERN MISMATCH",a[0])
    opts={m.group(1):l[4:] for l in b for m in [re.match(r"\(([A-D])\) ",l)] if m}
    for l in b:
        m=re.match(r"ANS: \(([A-D])\) (.*)$",l)
        if m and opts.get(m.group(1))!=m.group(2): print("ANS MISMATCH",b[0])
    ta=[l for l in a if l.startswith("T: ")]; tb=[l for l in b if l.startswith("T: ")]
    if ta:
        la=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )",ta[0]); lb=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*|( \|\| )",tb[0])
        if la!=lb: print("TIP LABEL MISMATCH",b[0])
    for x,y in zip([l for l in a if l.startswith(("E: ","T: ","S: "))],[l for l in b if l.startswith(("E: ","T: ","S: "))]):
        if x.count("**")!=y.count("**"): print("BOLD COUNT",b[0],x[:3],x.count("**"),y.count("**"))
        if sorted(re.findall(r"Q\{\{[^}]*\}\}",x))!=sorted(re.findall(r"Q\{\{[^}]*\}\}",y)): print("QREF",b[0])
txt="\n".join(kn)
for bad in ["—","(A)(","[A]"]:
    pass
print("emdash",txt.count("—"))
print("single-letter brackets",re.findall(r"\([A-D]\)",re.sub(r"(?m)^(\([A-D]\) |ANS: \([A-D]\) )","",txt))[:5])
print("nested",[l[:40] for l in kn if re.search(r"\([^()]*\([^()]*\)[^()]*\([^()]*\)",l)][:0])
