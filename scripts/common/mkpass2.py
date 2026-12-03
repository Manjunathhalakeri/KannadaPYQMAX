import glob, re, os, collections
flagre = re.compile(r"\([a-dA-D]\)|ಆಯ್ಕೆ|ಆಪ್ಷನ್|ಉತ್ತರ|ಆರಿಸಿ|ಆರಿಸು|ಹೇಳಿಕೆ|ಸರಿ|ತಪ್ಪು|ತಪ್ಪಾ|eliminate|ಹೊರಹಾಕ|ಕೈಬಿಡಿ|ಹೊಡೆದು|ಪ್ರಶ್ನೆ|ಆದ್ದರಿಂದ")
chap=collections.OrderedDict()
for f in sorted(glob.glob("mnem/in_ch*_k2_p*.txt")):
    m=re.match(r"mnem/in_(ch\w+_k2)_p(\d+)\.txt",f.replace("\\","/")); ch=m.group(1)
    cur={}
    o="mnem/v1/out_%s_p%s.txt"%(ch,m.group(2))
    for l in open(o,encoding="utf-8-sig").read().splitlines():
        if "|" in l: i,t=l.split("|",1); cur[i.strip()]=t.strip()
    for e in [e for e in re.split(r"(?m)^(?==== )",open(f,encoding="utf-8").read()) if e.strip()]:
        i=re.match(r"=== (\S+) \|",e).group(1)
        c=cur.get(i,"")
        e2=re.sub(r"OLD_MNEMONIC:.*", lambda _: "CURRENT_MNEMONIC: "+c, e, flags=re.S).rstrip()+"\n\n"
        chap.setdefault(ch,[]).append((i, bool(flagre.search(c)), e2))
tot={"A":0,"B":0}; lst=[]
for ch,ents in chap.items():
    for kind,sel,sz in (("A",True,34),("B",False,45)):
        part=[e for e in ents if e[1]==sel]
        if not part: continue
        k=max(1,round(len(part)/sz)); per=-(-len(part)//k)
        for j in range(k):
            chunk=part[j*per:(j+1)*per]
            fn="mnem/in2%s_%s_%02d.txt"%(kind,ch,j+1)
            open(fn,"w",encoding="utf-8").write("".join(x[2] for x in chunk))
            lst.append((fn,len(chunk))); tot[kind]+=len(chunk)
print(tot, len(lst))
open("mnem/chunks2.txt","w").write("\n".join("%s %d"%x for x in lst))
