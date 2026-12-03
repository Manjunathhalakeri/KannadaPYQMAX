import json,os
OUT=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_04.jsonl'
M={'ಎ':'a','ಬಿ':'b','ಸಿ':'c','ಡಿ':'d','?':'?','a':'a','b':'b','c':'c','d':'d'}
def emit(page,chap,recs,key):
    """recs: list of (n, tags, stem, [opts]); key: dict n->letter (ಎ/ಬಿ/... or a-d)"""
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT,encoding='utf-8'):
            if l.strip():
                o=json.loads(l); done.add(o['ref'])
    with open(OUT,'a',encoding='utf-8') as f:
        for n,tags,stem,opts in recs:
            ref=f'{chap}-{n}'
            if ref in done: continue
            a=M.get(key.get(n,'?'),'?')
            f.write(json.dumps({'src':'brk','ref':ref,'page':page,'tags':tags,'lang':'kn','stem':stem,'opts':opts,'ans':a,'expl':''},ensure_ascii=False)+'\n')
