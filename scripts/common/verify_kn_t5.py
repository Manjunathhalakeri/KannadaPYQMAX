import re,sys
SP=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
for stem in ["71_e","79_a","79_b"]:
    s=open(SP+"\\m11\\src_%s.txt"%stem,encoding="utf-8").read().split("\n")
    k=open(SP+"\\k11\\src_%s_01.txt"%stem,encoding="utf-8").read().split("\n")
    def cnt(L):
        return dict(ent=sum(l.startswith("=== ") for l in L),ans=sum(l.startswith("ANS: ") for l in L),opt=sum(bool(re.match(r"\([A-D]\) ",l)) for l in L),E=sum(l.startswith("E: ") for l in L),T=sum(l.startswith("T: ") for l in L),S=sum(l.startswith("S: ") for l in L),blank=sum(l=="" for l in L))
    print(stem,cnt(s),cnt(k))
    hs=[l for l in s if l.startswith("=== ")]; hk=[l for l in k if l.startswith("=== ")]
    print(" headers equal",hs==hk)
    opts={}
    for l in k:
        m=re.match(r"\(([A-D])\) (.*)",l)
        if m: opts[m.group(1)]=m.group(2)
        if l.startswith("ANS: "):
            m=re.match(r"ANS: \(([A-D])\) (.*)",l)
            if opts.get(m.group(1))!=m.group(2): print(" ANS MISMATCH",l[:50])
            opts={}
    bad=[l[:40] for l in k if "—" in l or "–" in l]
    print(" dashes",bad)
    for i,l in enumerate(k):
        if l.startswith("T: "):
            lab=re.findall(r"\*\*(Mnemonic|Elimination|Special point):\*\*",l)
            sl=[x for x in s if x.startswith("T: ")]
    ts=[re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*|\|\|",x) for x in s if x.startswith("T: ")]
    tk=[re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*|\|\|",x) for x in k if x.startswith("T: ")]
    print(" T tokens equal",ts==tk)
    bs=[x.count("**") for x in s if x.startswith(("E: ","T: ","S: "))]
    bk=[x.count("**") for x in k if x.startswith(("E: ","T: ","S: "))]
    print(" bold marker counts equal",bs==bk, [ (i,a,b) for i,(a,b) in enumerate(zip(bs,bk)) if a!=b])
    print(" capital-bracket in non-option lines",len([l for l in k if re.search(r"\\([A-D]\\)",l) and not re.match(r"(\\([A-D]\\) |ANS: |ಪ್ರತಿಪಾದನೆ \\(A\\)|ಕಾರಣ \\(R\\))",l)]))
    print(" Q refs",re.findall(r"Q\{\{\w+\}\}",open(SP+"\\m11\\src_%s.txt"%stem,encoding="utf-8").read()),re.findall(r"Q\{\{\w+\}\}","\n".join(k)))
