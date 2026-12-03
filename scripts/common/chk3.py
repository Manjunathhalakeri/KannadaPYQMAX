import glob, json, pymupdf, re
bad=0
for n in list(range(1,17))+["17a","17b"]+list(range(18,27)):
    key = ("ch%02d_k2" % n) if isinstance(n,int) else "ch%s_k2" % n
    d=pymupdf.open(key+"_raw3.pdf"); t="".join(p.get_text() for p in d)
    m=json.load(open(key+"_meta.json",encoding="utf-8"))
    a=len(re.findall(r"\d+\. ಉತ್ತರ:",t)); mn=t.count("ನೆನಪಿನ ಸೂತ್ರ"); see=t.count("ನೋಡಿ (See Q.")
    ok = a==m["n"]
    if not ok: bad+=1
    print(key, len(d), "answers",a,"of",m["n"], "see",see, "mnem",mn, "" if ok else "MISMATCH")
print("bad",bad)
