import glob, re, os
done=[]; part=[]; none=[]
for f in sorted(glob.glob("mnem/in2?_*.txt")):
    b=os.path.basename(f); kind=b[3]; rest=b[5:-4]   # ch01_k2_01
    ch,_,num=rest.rpartition("_")
    o="mnem/out2_%s_%s%s.txt"%(ch,kind,num)
    ids=re.findall(r"(?m)^=== (\S+) \|", open(f,encoding="utf-8").read())
    if not os.path.exists(o): none.append(b); continue
    lines=[l for l in open(o,encoding="utf-8-sig").read().splitlines() if l.strip()]
    oi=[l.split("|",1)[0].strip() for l in lines]
    if oi==ids: done.append(b)
    else: part.append((b,len(oi),len(ids)))
print("complete",len(done)); print("partial",part); print("missing",none)
