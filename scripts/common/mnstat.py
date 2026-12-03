import glob, re, os
done=[]; part=[]; none=[]
for f in sorted(glob.glob("mnem/in_ch*_p*.txt")):
    n=os.path.basename(f)[3:]
    ids=re.findall(r"(?m)^=== (\S+) \|", open(f,encoding="utf-8").read())
    o="mnem/out_"+n
    if not os.path.exists(o): none.append(n); continue
    lines=[l for l in open(o,encoding="utf-8-sig").read().splitlines() if l.strip()]
    oi=[l.split("|",1)[0].strip() for l in lines]
    if oi==ids and all("|" in l and l.split("|",1)[1].strip() for l in lines): done.append(n)
    else: part.append((n,len(oi),len(ids)))
print("complete",len(done)); print("partial",part); print("missing",len(none)); print(none)
