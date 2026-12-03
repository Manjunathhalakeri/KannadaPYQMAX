import json,os
H=os.path.dirname(os.path.abspath(__file__))
def save(page,chap,qs,suf=''):
    fn=os.path.join(H,'brk14parts',f'p{page}{suf}.jsonl')
    with open(fn,'w',encoding='utf-8') as f:
        for n,tags,stem,opts,ans in qs:
            f.write(json.dumps({"src":"brk","ref":f"{chap}-{n}","page":page,"tags":tags,"lang":"kn","stem":stem,"opts":opts,"ans":ans,"expl":""},ensure_ascii=False)+'\n')
    print(fn,len(qs))
