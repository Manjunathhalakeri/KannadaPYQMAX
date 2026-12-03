import json,os
OUT=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\imgMod_01.jsonl"
def page(pg, recs):
    """recs: list of (tags, stem, opts, ans)"""
    old=[]
    if os.path.exists(OUT):
        old=[l for l in open(OUT,encoding='utf-8').read().splitlines() if l.strip() and json.loads(l)['page']!=pg]
    new=[]
    for i,(tags,stem,opts,ans) in enumerate(recs,1):
        new.append(json.dumps({"src":"imgMod","ref":f"{pg}.{i}","page":pg,"tags":tags,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":""},ensure_ascii=False))
    allr=old+new
    allr.sort(key=lambda l:(json.loads(l)['page'],float(json.loads(l)['ref'].split('.')[1])))
    open(OUT,'w',encoding='utf-8').write("\n".join(allr)+"\n")
    print(pg,len(new),"written; total",len(allr))
