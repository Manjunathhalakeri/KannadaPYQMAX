import json,os
OUT=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMed_01.jsonl"
def add(page, recs):
    old=[]
    if os.path.exists(OUT):
        old=[l for l in open(OUT,encoding="utf-8").read().splitlines() if l.strip() and json.loads(l)["page"]!=page]
    new=[]
    for i,(tags,stem,opts,ans,*rest) in enumerate(recs,1):
        ref=rest[0] if rest else "%d.%d"%(page,i)
        new.append(json.dumps({"src":"imgMed","ref":ref,"page":page,"tags":tags,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":""},ensure_ascii=False))
    allr=old+new
    allr.sort(key=lambda l:json.loads(l)["page"])
    open(OUT,"w",encoding="utf-8").write("\n".join(allr)+"\n")
    print(page,len(new))
