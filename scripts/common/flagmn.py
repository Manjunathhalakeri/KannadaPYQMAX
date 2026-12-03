import glob, re, collections
ents={}
for f in sorted(glob.glob("mnem/out_ch*.txt")):
    for l in open(f,encoding="utf-8-sig").read().splitlines():
        if "|" in l:
            i,t=l.split("|",1); ents[i.strip()]=t.strip()
print(len(ents))
pats={"opt":r"\([a-dA-D]\)|\b[ABCD]\b ?(ಮತ್ತು|ಅಥವಾ)|ಆಯ್ಕೆ|ಆಪ್ಷನ್","ans":r"ಉತ್ತರ|ಆರಿಸಿ|ಆರಿಸು|ಆಯ್ಕೆ ಮಾಡಿ","stmt":r"ಹೇಳಿಕೆ","verd":r"ಸರಿ|ತಪ್ಪು|ತಪ್ಪಾ|ಸರಿಯ|ಸರಿಯಾ|ಸರಿಯಲ್ಲ","elim":r"eliminate|ಹೊರಹಾಕ|ಕೈಬಿಡಿ|ಬಿಡಿ\b|ಹೊಡೆದು","not":r"ಅಲ್ಲ\b"}
c=collections.Counter(); flag=set()
for i,t in ents.items():
    for k,p in pats.items():
        if re.search(p,t): c[k]+=1
    if re.search(pats["opt"]+"|"+pats["ans"]+"|"+pats["stmt"]+"|"+pats["verd"]+"|"+pats["elim"],t): flag.add(i)
print(c, len(flag))
import random; random.seed(3)
for i in random.sample(sorted(flag),6): print(i, ents[i][:230])
print("----- unflagged sample")
for i in random.sample(sorted(set(ents)-flag),6): print(i, ents[i][:230])
open("mnem/flagged_ids.txt","w").write("\n".join(sorted(flag)))
