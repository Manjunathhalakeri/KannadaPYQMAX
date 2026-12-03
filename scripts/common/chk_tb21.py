import re,sys
d=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\book\H21"
src=open(d+r"\src_H21.txt",encoding="utf-8").read()
ids=set(re.findall(r"^=== (H\d+)",src,re.M))
t=open(d+r"\extras_tb.md",encoding="utf-8").read()
blocks=re.split(r"^## after=",t,flags=re.M)[1:]
seen=[];nt=nm=0
for b in blocks:
    lines=b.strip().split("\n");g=lines[0].strip();seen.append(g)
    if g not in ids: print("MISSING",g)
    if "\u2014" in b: print("EMDASH",g)
    body=lines[2:]
    if body[0].startswith("@mindmap"):
        nm+=1;br=[l for l in body[1:] if l.startswith("- ")]
        if not 3<=len(br)<=6: print("BR",g,len(br))
        if "|" in b: print("PIPE",g)
        for l in br:
            lab,leaves=l[2:].split(":",1)
            if len(lab.split())>4: print("LAB",g,lab)
            lv=[x.strip() for x in leaves.split(";")]
            if not 1<=len(lv)<=4: print("NLEAF",g,lab)
            for x in lv:
                if len(x.split())>7: print("LEAF",g,x)
    else:
        nt+=1;rows=[l for l in body if l.startswith("|")]
        nc=len(rows[0].strip("|").split("|"))
        if not 2<=nc<=4: print("COLS",g)
        if not 3<=len(rows)-2<=9: print("ROWS",g,len(rows)-2)
        for r in rows:
            if len(r.strip().strip("|").split("|"))!=nc: print("ROWCOL",g,r[:40])
print("dups",[x for x in set(seen) if seen.count(x)>1])
print("tables",nt,"mindmaps",nm)
