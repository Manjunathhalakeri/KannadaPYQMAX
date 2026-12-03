import json
OUT=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMod_04.jsonl"
def add(page, recs):
    with open(OUT,"a",encoding="utf-8") as f:
        for i,(tags,stem,opts,ans) in enumerate(recs,1):
            f.write(json.dumps({"src":"imgMod","ref":f"{page}.{i}","page":page,"tags":tags,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":""},ensure_ascii=False)+"\n")
    print(page,len(recs))
