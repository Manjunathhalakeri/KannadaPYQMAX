import json, glob, collections, re
c=collections.Counter(); yrs=collections.defaultdict(set)
for f in sorted(glob.glob("ch*_k2_meta.json")):
    for t in json.load(open(f,encoding="utf-8"))["tags"]:
        y=re.findall(r"\b(19\d\d|20\d\d)\b",t)
        k=re.sub(r"\b(19|20)\d\d\b","",t); k=re.sub(r"\([^)]*\)|\b\d{1,2}\s+[A-Z][a-z]{2,8}\b|\b(Pre|Prelims?|Mains?)\b","",k); k=re.sub(r"\s+"," ",k).strip(" -/")
        c[k]+=1; yrs[k].update(y)
print(len(c))
for k,v in c.most_common(): print(v,"|",k,"|",min(yrs[k]) if yrs[k] else "",max(yrs[k]) if yrs[k] else "")
