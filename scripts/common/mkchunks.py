import glob, re, os
tot=0; chunks=[]
for f in sorted(glob.glob("mnem/in_ch*_k2.txt")):
    name=os.path.basename(f)[3:-4]
    ents=[e for e in re.split(r"(?m)^(?==== )", open(f,encoding="utf-8").read()) if e.strip()]
    n=len(ents); k=max(1,round(n/32)); per=-(-n//k)
    for j in range(k):
        part=ents[j*per:(j+1)*per]
        pf="mnem/in_%s_p%02d.txt"%(name,j+1)
        open(pf,"w",encoding="utf-8").write("".join(part))
        chunks.append((pf,len(part)))
    tot+=n
print(tot,len(chunks))
open("mnem/chunks.txt","w").write("\n".join("%s %d"%c for c in chunks))
