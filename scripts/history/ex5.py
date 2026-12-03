import json,re
t=open("parse_ssc.py",encoding="utf-8-sig").read()
exec(t.split("QM=list")[0])
for n in (229,332,597,777,901,307,308):
    for m in re.finditer(r"(?<![\w.])(Q|Sol)\.\s*%d\b"%n,text):
        print(n, ascii(text[m.start()-60:m.start()+300])); print()

