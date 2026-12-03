import json,re,random
r=json.load(open("ssc_stage1.json",encoding="utf-8"))
ROM=["I","II","III","IV","V"]
def seq_insert(s, patterns):
    """patterns: list of regex strings, in sequence order; each matched in order after previous; insert \n before each if >=2 found"""
    pos=0;found=[]
    for p in patterns:
        m=re.compile(p).search(s,pos)
        if not m: break
        found.append(m.start(1) if m.groups() else m.start()); pos=m.end()
    if len(found)>=2:
        for f in reversed(found):
            if f>0: s=s[:f].rstrip()+"\n"+s[f:]
    return s
def fmt(s):
    s=s.replace("\u0435","e").replace("\u2160","I")
    s=re.sub(r"\s+"," ",s).strip()
    # statement-style
    s=re.sub(r"(?<=\S) (?=(?:Statement|Statements)[\s-]*(?:\d|I{1,3}\b|IV\b|[A-D]\b)\s*[:.\-])","\n",s)
    s=re.sub(r"(?<=\S) (?=(?:Assertion|Reason)\s*\([AR]\)\s*[:\-])","\n",s)
    s=seq_insert(s,[r"(?:(?<=\s)|^)(%d)\.\s+(?=[A-Z'\"\u2018\u201c(0-9])"%i for i in range(1,7)])
    s=seq_insert(s,[r"(?:(?<=\s)|^)(%s)\.\s*(?=[A-Z'\"\u2018\u201c(])"%c for c in "ABCDEF"])
    s=seq_insert(s,[r"(?:(?<=\s)|^)(%s)\.\s+(?=[A-Z'\"\u2018\u201c(])"%c for c in ROM])
    s=seq_insert(s,[r"(?:(?<=\s)|^)(\(%s\))\s+(?=[A-Z'\"\u2018\u201c(])"%c for c in "ABCDEF"])
    s=seq_insert(s,[r"(?:(?<=\s)|^)(\(%d\))\s+(?=[A-Z'\"\u2018\u201c(])"%i for i in range(1,7)])
    if "\n" in s:
        s=re.sub(r"(?<=\S) (?=(?:Which of the (?:above|given|following|statements|pairs)|Select the (?:correct|right)|Choose the (?:correct|right)|How many of the|Using the codes|Codes\s*:|Give the correct|Based on the above|Arrange the above)\b)","\n",s)
    s=re.sub(r"(?<=\S) (?=List[\s-]*I\b(?!I))","\n",s)
    s=re.sub(r"(?<=\S) (?=List[\s-]*II\b)","\n",s)
    return s
def cleanopt(o): return re.sub(r"\s+"," ",o.replace("\u0435","e").replace("\u2160","I")).strip()
out=[]
for x in r:
    y=dict(x)
    y["stem"]=fmt(x["stem"]); y["opts"]=[cleanopt(o) for o in x["opts"]]
    y["expl"]=re.sub(r"\s+"," ",x["expl"].replace("\u0435","e").replace("\u2160","I")).strip()
    out.append(y)
with open("raw/ssc.jsonl","w",encoding="utf-8") as f:
    for y in out: f.write(json.dumps(y,ensure_ascii=False)+"\n")
json.dump(out,open("ssc_final.json","w",encoding="utf-8"),ensure_ascii=False)
print(len(out))

