import json,os
OUT=r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_07.jsonl'
def emit(page,chap,recs):
    """recs: list of (n, tags, stem, [opts], ans a-d/?)"""
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT,encoding='utf-8'):
            if l.strip(): done.add(json.loads(l)['ref'])
    k=0
    with open(OUT,'a',encoding='utf-8') as f:
        for n,tags,stem,opts,a in recs:
            ref=f'{chap}-{n}'
            if ref in done: continue
            assert a in 'abcd?' and len(a)==1
            f.write(json.dumps({'src':'brk','ref':ref,'page':page,'tags':tags,'lang':'kn','stem':stem,'opts':opts,'ans':a,'expl':''},ensure_ascii=False)+'\n'); k+=1
    print(page,'wrote',k)
