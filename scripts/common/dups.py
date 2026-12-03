import re, glob, os, sys, json
def parse(d):
    ents=[]
    for f in sorted(glob.glob(os.path.join(d,"src_*.txt"))):
        t=open(f,encoding="utf-8-sig").read()
        for blk in re.split(r"(?m)^(?==== )", t):
            m=re.match(r"=== (\S+) \| ?(.*)", blk)
            if not m: continue
            lines=blk.splitlines()[1:]
            stem=[];opts=[];ans="";
            for ln in lines:
                if ln.startswith("ANS:"): ans=ln[4:].strip(); break
                if re.match(r"^\([A-D]\)",ln): opts.append(ln)
                else: stem.append(ln)
            ents.append(dict(id=m.group(1),tags=m.group(2),stem=" ".join(stem),opts=opts,ans=ans,file=os.path.basename(f)))
    return ents
def toks(s):
    s=re.sub(r"[^\w\s]"," ",s.lower()); return set(w for w in s.split() if len(w)>2)
def jac(a,b): 
    return len(a&b)/max(1,len(a|b))
if __name__=="__main__":
    tot=0
    for d in sorted(glob.glob("m[0-9][0-9]")):
        e=parse(d)
        T=[toks(x["stem"]+" "+" ".join(x["opts"])) for x in e]
        S=[toks(x["stem"]) for x in e]
        A=[toks(x["ans"]) for x in e]
        pairs=[]
        for i in range(len(e)):
            for j in range(i+1,len(e)):
                a=jac(T[i],T[j]); b=jac(S[i],S[j]); c=jac(A[i],A[j])
                if a>=0.6 or (b>=0.6 and c>=0.5): pairs.append((i,j,round(a,2),round(b,2),round(c,2)))
        print(d,len(e),"cand pairs",len(pairs)); tot+=len(pairs)
    print("total",tot)
