import json,re,sys
pages=json.load(open("pages_ssc.json",encoding="utf-8"))
# flat text with page offsets
parts=[];offs=[];pos=0
for pi,ls in enumerate(pages):
    for l in ls:
        parts.append(l)
        offs.append((pos,pi+1))
        pos+=len(l)+1
def join(lines):
    out=""
    for l in lines:
        if out and out.endswith("-") and len(out)>1 and out[-2].isalpha() and l[:1].islower(): out+=l
        elif out: out+=" "+l
        else: out=l
    return out
# build text with careful hyphen join; track page by line index
text="";linepos=[]
for pi,ls in enumerate(pages):
    for l in ls:
        if text and text.endswith("-") and len(text)>1 and text[-2].isalpha() and l[:1].islower():
            linepos.append((len(text),pi+1)); text+=l
        else:
            if text: text+=" "
            linepos.append((len(text),pi+1)); text+=l
import bisect
starts=[p for p,_ in linepos]
def page_at(off):
    k=bisect.bisect_right(starts,off)-1
    return linepos[max(k,0)][1]
TAG=re.compile(r"SSC\s+[A-Za-z .&/()-]*?\d{1,2}/\d{1,2}/\d{4}\s*\(Shift\s*\d\)")
QM=list(re.finditer(r"(?<![\w.])Q\.\s*(\d+)\.?\s*",text))
SM=list(re.finditer(r"Sol\.\s*(\d+)\.?\s*\(([a-dA-D])\)\s*",text))
print(len(QM),len(SM))
recs=[];issues=[]
solbynum={}
for m in SM: solbynum.setdefault(int(m.group(1)),[]).append(m)
for qi,m in enumerate(QM):
    n=int(m.group(1))
    qend=QM[qi+1].start() if qi+1<len(QM) else len(text)
    sols=[s for s in solbynum.get(n,[]) if m.end()<=s.start()<qend]
    if not sols: issues.append((n,"nosol")); body=text[m.end():qend]; expl="";ans="?"
    else:
        s=sols[0]; body=text[m.end():s.start()]; expl=text[s.end():qend].strip(); ans=s.group(2).lower()
    tags=""
    tm=TAG.search(body)
    if tm:
        tags=tm.group(0).strip(); body=(body[:tm.start()]+" "+body[tm.end():])
    body=re.sub(r"\s+"," ",body).strip()
    # options
    opts=None
    idx=[(x.start(),x.end()) for x in re.finditer(r"\(([a-d])\)\s*",body)]
    letters=[body[a+1] for a,_ in idx]
    # find last a-b-c-d chain
    best=None
    for i,(a,e) in enumerate(idx):
        if letters[i]=="a":
            chain=[i];need="b"
            for j in range(i+1,len(idx)):
                if letters[j]==need:
                    chain.append(j); need=chr(ord(need)+1)
                    if need=="e": break
            if len(chain)>=2: best=chain
    if best:
        stem=body[:idx[best[0]][0]].strip()
        opts=[]
        for k,ci in enumerate(best):
            e=idx[ci][1]; en=idx[best[k+1]][0] if k+1<len(best) else len(body)
            opts.append(body[e:en].strip())
    else:
        stem=body; opts=[]; issues.append((n,"noopts"))
    if len(opts)!=4: issues.append((n,"nopts=%d"%len(opts)))
    recs.append(dict(src="ssc",ref=str(n),page=page_at(m.start()),tags=tags,lang="en",stem=stem,opts=opts,ans=ans,expl=expl))
json.dump(recs,open("ssc_stage1.json","w",encoding="utf-8"),ensure_ascii=False)
print(len(recs),issues)

