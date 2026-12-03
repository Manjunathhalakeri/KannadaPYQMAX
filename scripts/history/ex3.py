import json,re
pages=json.load(open("pages_ssc.json",encoding="utf-8"))
for i,ls in enumerate(pages):
    for j,l in enumerate(ls):
        if re.search(r"\b(19|20)\d\d\b",l) and re.search(r"(SSC|Shift|CGL|CHSL|MTS|CPO|GD|Exam)",l,re.I): print(i+1,l)
