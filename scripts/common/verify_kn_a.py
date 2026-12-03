import re,glob,sys
M=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\m12"
K=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\k12"
stems="92_b 92_c 92_d 92_e 92_f 92_g 93_a 93_b 93_c 99_a 99_b".split()
def cnt(t):
    L=t.split("\n")
    return dict(ent=sum(l.startswith("=== ") for l in L),ans=sum(l.startswith("ANS: ") for l in L),
      opt=sum(bool(re.match(r"\([A-D]\) ",l)) for l in L),E=sum(l.startswith("E: ") for l in L),
      T=sum(l.startswith("T: ") for l in L),S=sum(l.startswith("S: ") for l in L),
      hd=sum(l.startswith("#") for l in L),bold=t.count("**"),bang=t.count("!!"),dash=t.count("\u2014"),
      sep=t.count(" || "))
tot=0
for s in stems:
    src=open(f"{M}\\src_{s}.txt",encoding="utf-8").read()
    files=sorted(glob.glob(f"{K}\\src_{s}_*.txt"))
    k="\n".join(open(f,encoding="utf-8").read() for f in files)
    a=cnt(src);b=cnt(k);tot+=b["ent"]
    bad=[x for x in a if x not in("bold",) and a[x]!=b[x]]
    if k.count("**")%2: bad.append("oddbold")
    # ANS vs option
    L=k.split("\n");opts={}
    for l in L:
        m=re.match(r"\(([A-D])\) (.*)",l)
        if m: opts[m.group(1)]=m.group(2)
        m=re.match(r"ANS: \(([A-D])\) (.*)",l)
        if m:
            if opts.get(m.group(1))!=m.group(2): bad.append("ANSmismatch "+L[L.index(l)][:30])
            opts={}
    # header lines identical & T labels
    sh=[l for l in src.split("\n") if l.startswith("=== ")];kh=[l for l in k.split("\n") if l.startswith("=== ")]
    if sh!=kh: bad.append("headers")
    st=[re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*",l) for l in src.split("\n") if l.startswith("T: ")]
    kt=[re.findall(r"\*\*(?:Mnemonic|Elimination|Special point):\*\*",l) for l in k.split("\n") if l.startswith("T: ")]
    if st!=kt: bad.append("Tlabels")
    # bold pairs per line
    sb=[l.count("**") for l in src.split("\n")];kb=[l.count("**") for l in k.split("\n")]
    # line count structure
    if len(src.split("\n"))!=len(k.split("\n")): bad.append(f"lines {len(src.split(chr(10)))} vs {len(k.split(chr(10)))}")
    print(s,b["ent"],"OK" if not bad else bad)
print("total",tot)
