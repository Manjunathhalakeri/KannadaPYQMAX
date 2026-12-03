import re,json,sys
SP=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist"
lines=json.load(open(SP+r"\w\lines.json",encoding="utf8"))
QS=re.compile(r'^(\d{1,3})\s*[\.\)]\s*(.*)$')
ANS=re.compile(r'^Ans\b\.?\s*[:\-]?\s*\(?\s*([a-dA-D])\s*\)?')
ANS2=re.compile(r'^Ans(?![a-z])')
TAG=re.compile(r'(\b(19|20)\d\d\b|\b\d{2}-\d{2}\b|\((Pre|Mains?|Main|Prelim\w*|I|II|I & II|A\.?C\.?|M)\)|\bPCS\b|\bPSC\b|\bCDS\b|\bNDA\b|\bUPSC\b|\bCAPF\b|\bIAS\b|\bRAS\b|\bMPPSC\b|\bBPSC\b|\bUPPCS\b|\bRPSC\b|\bUKPSC\b|\bJPSC\b|\bHPPSC\b|\bCGPSC\b|\bTGT\b|\bPGT\b|\bUGC\b|\bNET\b|\bSSC\b|\bRO\b|\bARO\b)')
recs=[]; cur=None; state="idle"; prev=0
def finish(c,ans):
    c["ans"]=ans; recs.append(c)
def start(n,rest,pg):
    return {"n":n,"page":pg,"lines":[rest] if rest else []}
def nxt_ok(n,state,cur):
    if state=="idle": return n==1 or n==prev+1
    if state=="after": return n==prev+1 or n==1
    if state=="q":
        hasopt=any(OPTL.match(x) or re.search(r'\(a\)',x) for x in cur["lines"]) and any(re.search(r'\(d\)',x) for x in cur["lines"])
        return hasopt and n==prev+1
    return False
OPTL=re.compile(r'^\(a\)')
def look(i):
    for j in range(i+1,min(i+45,len(lines))):
        tt=lines[j][1]
        if ANS2.match(tt): return False
        if re.search(r'\(a\)',tt): return True
    return False
for idx,(pg,t) in enumerate(lines):
    if state=="q" and ANS2.match(t):
        m=ANS.match(t)
        cur['ansline']=t; cur['ansidx']=idx; finish(cur,m.group(1).lower() if m else "?"); state="after"; continue
    m=QS.match(t)
    if not m:
        m2=re.match(r'^(\d{1,3})\s+([A-Z].{14,})$',t)
        if m2 and int(m2.group(1))==prev+1: m=m2
    if not m:
        m3=re.match(r'^(\d{1,3})$',t)
        if m3 and int(m3.group(1))==prev+1: m=m3
    if m:
        n=int(m.group(1))
        rest=(m.group(2) if m.lastindex>=2 else '').strip()
        nl=lines[idx+1][1] if idx+1<len(lines) else ""
        nl3=" ".join(x[1] for x in lines[idx+1:idx+6])
        cand = (n<=3) or (prev+1<=n<=prev+5)
        okrest=False
        if cand:
            if rest=="":
                if len(nl3)>=25 and (nl[:1].isalpha() or nl[:1] in "“‘'\"") and not re.match(r'^([A-D]|\d{1,3})\s*[\.\)]',nl) and not nl.startswith("Ans"): okrest=True
                elif n==prev+1 and re.match(r'^(\(a\)|[1-5A-E]\.?$|\($)',nl): okrest=True
            elif n==prev+1: okrest = len(rest)>=4 or n>=6
            else: okrest = len(rest)>=15
        if state=="q":
            hasopt=any(re.search(r'\(a\)',x) for x in cur["lines"]) and any(re.search(r'\(d\)',x) for x in cur["lines"])
            okst = hasopt
        else: okst=True
        if okrest and okst and look(idx):
            if state=="q":
                finish(cur,"?")  # missing answer
            cur=start(n,(m.group(2) if m.lastindex>=2 else ''),pg); prev=n; state="q"; continue
    if state=="q": cur["lines"].append(t)
    elif state=="after" and recs and TAG.search(t) and re.search(r'[A-Za-z]{3,}',t) and len(t)<90 and len(recs[-1].get("post",[]))<4 and not ANS2.match(t):
        recs[-1].setdefault("post",[]).append(t)
if state=="q": finish(cur,"?")
print(len(recs))
json.dump(recs,open(SP+r"\w\recs_raw.json","w",encoding="utf8"),ensure_ascii=False)







