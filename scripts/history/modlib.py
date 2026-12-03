import json,sys,os
OUT=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMod_02.jsonl"
def add(page, recs):
    # remove existing records of this page (idempotent)
    keep=[]
    if os.path.exists(OUT):
        for l in open(OUT,encoding="utf-8"):
            if l.strip() and json.loads(l)["page"]!=page: keep.append(l.rstrip("\n"))
    with open(OUT,"w",encoding="utf-8",newline="\n") as f:
        for l in keep: f.write(l+"\n")
        for i,(tag,stem,opts,ans) in enumerate(recs,1):
            f.write(json.dumps({"src":"imgMod","ref":f"{page}.{i}","page":page,"tags":tag,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":""},ensure_ascii=False)+"\n")
    print(page,len(recs))
