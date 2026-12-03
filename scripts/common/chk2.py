import glob, re, collections
ban=re.compile(r"ಹೇಳಿಕೆ|ಆಯ್ಕೆ|ಉತ್ತರ|ಪ್ರಶ್ನೆ|ತಪ್ಪು|ತಪ್ಪಾ|ಆರಿಸಿ|ಆರಿಸು|\([a-dA-D]\)|eliminate|ಸರಿಯಾದ ಉತ್ತರ|ಸರಿ\b|ಸರಿಯ")
tot=0; rew=0; hits=[]; ids=collections.Counter(); ml=0
for f in sorted(glob.glob("mnem/out2_*.txt")):
    for l in open(f,encoding="utf-8-sig").read().splitlines():
        if "|" not in l: continue
        i,t=l.split("|",1); t=t.strip(); tot+=1
        if t.upper()=="KEEP": continue
        rew+=1
        plain=t.replace("**","")
        if len(plain)>260: ml+=1
        if ban.search(t): hits.append((f.split("out2_")[1][:10],i.strip(),ban.search(t).group(0),t[:110]))
print("lines",tot,"rewritten",rew,"too long(>260)",ml,"banned hits",len(hits))
for h in hits[:25]: print(h)
