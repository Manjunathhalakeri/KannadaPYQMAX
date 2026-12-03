import json,collections
rs=[json.loads(l) for l in open(r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMod_05.jsonl",encoding="utf-8")]
print(len(rs), sum(r["ans"]=="?" for r in rs), collections.Counter(r["page"] for r in rs))
print([r["ref"] for r in rs if len(r["opts"])!=4 or not r["stem"] or r["ans"] not in "abcd"])
print(collections.Counter(r["ans"] for r in rs))
