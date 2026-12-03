import json
P=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMod_04.jsonl"
rs=[json.loads(l) for l in open(P,encoding="utf-8")]
for r in rs:
    if r["ref"]=="69.7": print(r["stem"][:40]); r["ans"]="a"
open(P,"w",encoding="utf-8").write("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rs))
from collections import Counter
print(len(rs),Counter(r["ans"] for r in rs),Counter(r["page"] for r in rs))
bad=[r["ref"] for r in rs if len(r["opts"])!=4 or not r["stem"] or r["ans"] not in "abcd"]
print(bad)
