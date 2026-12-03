import json, glob, collections
c=collections.Counter(); tot=0
for f in sorted(glob.glob("ch*_k2_meta.json")):
    j=json.load(open(f,encoding="utf-8")); tot+=j["n"]
    c.update(j["tags"])
print(tot); 
for k,v in c.most_common(): print(v, k)
print(json.load(open("ch01_k2_meta.json",encoding="utf-8"))["title"])
