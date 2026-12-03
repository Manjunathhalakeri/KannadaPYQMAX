import glob, json, os
from dups import parse, toks, jac
tot=0; out={}
for d in sorted(glob.glob("m[0-9][0-9]"))+["m17b"]:
    e=parse(d)
    T=[toks(x["stem"]+" "+" ".join(x["opts"])) for x in e]
    S=[toks(x["stem"]) for x in e]; A=[toks(x["ans"]) for x in e]
    pairs=[]
    for i in range(len(e)):
        for j in range(i+1,len(e)):
            a=jac(T[i],T[j]); b=jac(S[i],S[j]); c=jac(A[i],A[j])
            if a>=0.42 or b>=0.5 or (c>=0.6 and b>=0.3) or (c>=0.8 and len(A[i])>=4 and b>=0.2):
                pairs.append((i,j,round(a,2),round(b,2),round(c,2)))
    out[d]=pairs; tot+=len(pairs); print(d,len(e),len(pairs))
print(tot)
