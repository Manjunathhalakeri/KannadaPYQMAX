import re
pats={"ssc":r"Sol\.\s*\d+","rrb":r"Ans\.\s*\(","cseA":r"\nAns\.?\s*[A-D]","cseM":r"\nAns\.?\s*[A-D]","cseX":r"\nAns\.?\s*[A-D]","chap":r"\n\d+\.\s","y33a":r"Ans\.\s*\(","y33m":r"Ans\.\s*\("}
for k,p in pats.items():
    t=open("hist/txt_%s.txt"%k,encoding="utf-8").read()
    print(k, len(re.findall(p,t)))
