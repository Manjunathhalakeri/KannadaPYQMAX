import pymupdf,re,json,sys,collections
PDF=r"C:\Users\SCL\Downloads\33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf"
OUT=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\y33m.jsonl"
d=pymupdf.open(PDF)
ZW=re.compile('[\u200b\u200c\u200d\ufeff\u00ad]')
HIN=re.compile(r'[A-Za-z0-9\u0080-\uffff]')
def clean(s):
    s=ZW.sub('',s).replace('\xa0',' ')
    return re.sub(r'\s+',' ',s).strip()

def get_lines(pn):
    pg=d[pn-1]
    res=[]
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            x0,y0=l["bbox"][0],l["bbox"][1]
            if y0>=722 or y0<=40: continue
            eng="";term=False;hindi=False;fb=None;nT=0
            full="";allbold=True;anyT=False
            for s in l["spans"]:
                t=s["text"]
                isT=s["font"].startswith("Times")
                if isT:
                    full+=t
                    if t.strip():
                        if fb is None or (nT==1 and not fb): fb=("Bold" in s["font"])
                        nT+=1
                        anyT=True
                        if "Bold" not in s["font"]: allbold=False
                    if term:
                        mk=re.search(r"\(\s*[a-e]\s*\)",t)
                        if mk:
                            term=False; eng+=" "; t=t[mk.start():]
                    if not term: eng+=t
                else:
                    if (not term) and eng.strip()=="" and fb is None and re.fullmatch(r"\s*\d{1,4}\s*\.?\s*",t) and "Bol" in s["font"]:
                        eng+=t; fb=True; continue
                    if HIN.search(t):
                        hindi=True
                        if (not term) and re.search(r"\(\s*[a-e]\s*\)\s*$",eng): continue
                        term=True
                    elif not term:
                        eng+=t
            e=eng
            if term:
                m=re.match(r'^(.*?)/(?:[\s\d().,:;\-]|\b[A-Z]\b|\bI{1,3}\b)*$',e,re.S)
                if m: e=m.group(1)
            e=clean(e)
            e=re.sub(r'\s*/\s*$','',e).strip()
            sa=re.fullmatch(r"\(?([a-e])\)?",re.sub(r"[^\x21-\x7e]","",full)) if (hindi and not l["spans"][0]["font"].startswith("Times") and not (len(l["spans"])>1 and l["spans"][0]["text"].strip()=="" and l["spans"][1]["font"].startswith("Times"))) else None
            if sa: e=""
            res.append(dict(sans=(sa.group(1) if sa else None),eng=e,full=clean(full),bold=(anyT and allbold),fb=bool(fb),term=term,hindi=hindi,x0=x0,y0=y0,page=pn))
    L=[r for r in res if r["x0"]<305]; R=[r for r in res if r["x0"]>=305]
    out=[]
    for grp in (L,R):
        cl=[];
        gmin=min([r["x0"] for r in grp if r["eng"] or r["hindi"]] or [0])
        def istag(r):
            return bool(re.search(r"(19|20)\d\d|\d\d-\d\d",r["full"])) and len(r["full"])<=90 and ((r["bold"] and r["x0"]-gmin>40) or (r["x0"]-gmin>60 and not re.match(r"^\(?[a-e]\)",r["full"])))
        for r in grp:
            if cl and not r.get("sans") and not cl[-1][0].get("sans") and not istag(r) and not istag(cl[-1][0]) and abs(r["y0"]-cl[-1][0]["y0"])<=3: cl[-1].append(r)
            else: cl.append([r])
        merged=[]
        for c_ in cl:
            nbk=[r for r in c_ if r["eng"] or r["hindi"] or r["full"]]
            if nbk: c_=nbk
            c_=sorted(c_,key=lambda r:r["x0"])
            if len(c_)==1: merged.append(c_[0]);continue
            f=c_[0]
            m=dict(f)
            m["eng"]=clean(" ".join(r["eng"] for r in c_ if r["eng"]))
            m["full"]=clean(" ".join(r["full"] for r in c_ if r["full"]))
            nb=[r for r in c_ if r["full"]]
            m["bold"]=bool(nb) and all(r["bold"] for r in nb)
            m["term"]=any(r["term"] for r in c_); m["hindi"]=any(r["hindi"] for r in c_)
            m["fb"]=f["fb"] if f["full"] or f["eng"] else any(r["fb"] for r in c_[:2])
            m["x0"]=f["x0"]
            merged.append(m)
        if merged:
            mn=min([r["x0"] for r in merged if r["eng"] or r["hindi"]] or [0])
            for r in merged: r["mn"]=mn
        out.extend(merged)
    return out
QS=re.compile(r'^(\d{1,4})\.\s*(\S.*)$')
ANS=re.compile(r'^Ans\b\s*[.:]?\s*:?\s*(?:\(\s*\)\s*)?\(\s*([a-eA-E*])|^Ans\b\s*[.:]?\s*\(\s*\)\s*([a-eA-E*])\s*:')
YEAR=re.compile(r'(19|20)\d\d|\d\d-\d\d')

def main(p0,p1):
    stream=[]
    for pn in range(p0,p1+1):
        stream.extend(get_lines(pn))
    recs=[];cur=None;state="idle";expected=None;orph=[];capt=False
    log=[]
    for ln in stream:
        e=ln["eng"]
        if not e and not ln["hindi"]: continue
        if ln["full"].startswith("Ans") and ANS.match(ln["full"]):
            mA=ANS.match(ln["full"])
            if cur is not None and state=="q":
                cur["ans"]=(mA.group(1) or mA.group(2)).lower(); state="ans"
            continue
        m=re.match(r'^(\d{1,4})\s*\.?\s*(.*)$',e)
        margin=abs(ln["x0"]-ln["mn"])<1.6
        if m and margin and ln["fb"] and (not ln["hindi"] or ln["term"]):
            n=int(m.group(1))
            if (state!="q" and (expected is None or n==expected or n==1)) or (state=="q" and (n==expected or (n==1 and any(re.match(r"^\(d\)",x["eng"]) for x in cur["lines"])))):
                if state=="q" and not cur["lines"] and n==int(cur["ref"]): ln=dict(ln);ln["eng"]=m.group(2);cur["page"]=ln["page"]; cur["lines"].append(ln) if ln["eng"] else None; continue
                prevrec=cur if state=="q" else None
                if state=="q": log.append(("newq-while-q",n,ln["page"]))
                if expected is not None and n!=expected and n!=1: log.append(("gap",expected,n,ln["page"]))
                cur=dict(ref=str(n),page=ln["page"],lines=[],ans="?",orph=orph);orph=[];capt=False;recs.append(cur);state="q";expected=n+1
                if prevrec is not None and prevrec["ans"]=="?": cur["pre"]=prevrec
                ln=dict(ln);ln["eng"]=m.group(2)
                if ln["eng"]: cur["lines"].append(ln)
                continue
            elif state!="q": log.append(("skipcand",n,expected,ln["page"]))
        if re.match(r'^\d{1,2}\.?$',e): continue
        if state=="q" and ln.get("sans"):
            cur["ans"]=ln["sans"]; continue
        if state=="q": cur["lines"].append(ln)
        elif state=="ans" and e:
            if capt or (ln["bold"] and len(e)>=15 and not YEAR.search(e)) or re.match(r"^\([a-e]\)",e):
                capt=True; orph.append(ln)
                if re.match(r"^\(d\)",e): capt=False
    return recs,log

NEWP=re.compile(r'^(Statement\b|\d+\.|\(?[ivxIVX]+\)\s|\(?[A-Ea-e]\)|[A-E]\.\s|List\b|Select\b|Choose\b|Using\b|Codes?\b|Assertion|Reason|Consider|Match|Arrange|Read\b|Which of the|Of the)')

def build(rec,extra=None):
    lines=rec["lines"]
    tags=[]
    k=len(lines)
    while k>0:
        ln=lines[k-1]
        if YEAR.search(ln["full"]) and len(ln["full"])<=90 and (ln["bold"] or (ln["x0"]-ln.get("mn",ln["x0"])>60 and not re.match(r"^\(?[a-e]\)",ln["full"]))):
            t=re.sub(r'\(\s*\)','',ln["full"]); t=clean(t)
            tags.insert(0,t);k-=1
        elif not ln["eng"] or (ln["term"] and not ln["bold"] and len(ln["eng"])<=12 and not re.match(r"^\(",ln["eng"])):
            k-=1
        else: break
    body=lines[:k]
    if extra: body=body+extra
    if rec.get("orph") and not any(re.match(r"^\(\s*a\b",l["eng"]) for l in body) and any(re.match(r"^\(\s*a\b",l["eng"]) for l in rec["orph"]):
        body=body+rec["orph"]
    MK=re.compile(r"\(\s*([a-e])\s*\)(?!\s*[-\u2013\u2014=])|\(\s*([a-e])(?=\s)(?!\s*\))|(?<![\w(])([a-e])\)")
    def cnt(i):
        return len(MK.findall(" ".join(l["eng"] for l in body[i:])))
    def split_opts(optlines):
        res=[]
        txt=" ".join(l["eng"] for l in optlines)
        ms=[];start=0
        for L_ in "abcde":
            m_=re.compile(r"(?:\(\s*%s\s*\)(?!\s*[-–—=])|(?<![\w(])%s\)|\(\s*%s(?=\s)(?!\s*\)))"%(L_,L_,L_)).search(txt,start)
            if not m_: break
            ms.append(m_);start=m_.end()
        if len(ms)<4:
            ms=list(MK.finditer(txt))[:5]
        if len(ms)==5 and (not txt[ms[4].end():].strip() or re.match(r"(?i)\s*question not attempt",txt[ms[4].end():])):
            txt=txt[:ms[4].start()]; ms=ms[:4]
        for i,m_ in enumerate(ms):
            end=ms[i+1].start() if i+1<len(ms) else len(txt)
            o=clean(txt[m_.end():end]); o=re.sub(r"\s*/\s*$","",o)
            o=re.sub(r"\s*/\s*[A-Z]{0,2}(?:\s*\([A-Za-z]{1,2}\))*\s*$","",o)
            o=re.sub(r"[\s(]+$","",o)
            res.append(o)
        return res
    cands=[i for i,ln in enumerate(body) if re.match(r"^\(\s*a\b",ln["eng"]) and cnt(i)>=4]
    if not cands:
        cands=[i for i,ln in enumerate(body) if re.match(r"^\(\s*[a-e]\b",ln["eng"]) and cnt(i)>=4][:1]
    ia=None
    for i in reversed(cands):
        o=split_opts(body[i:])
        if len(o)>=4 and all(x.strip() for x in o[:4]): ia=i;break
    if ia is None and cands: ia=cands[-1]
    if ia is None:
        stemlines=body;optlines=[]
    else:
        stemlines=body[:ia];optlines=body[ia:]
    paras=[];prev=None;gap=False
    for ln in stemlines:
        t=ln["eng"]
        if ln["term"] and re.fullmatch(r"[\d\s().,:;\-]+",t or "x") and paras and "/" not in ln["full"][:len(t)+4]: t=""
        if not t:
            if ln["hindi"]: gap=True
            continue
        newp = (not paras) or gap or prev["term"] or NEWP.match(t)
        if newp: paras.append(t)
        else:
            if paras[-1].endswith('-'): paras[-1]+=t
            else: paras[-1]+=" "+t
        gap=False
        prev=ln
    paras=[re.sub(r'[\s(]+$','',re.sub(r'(?<=[?.:\-\s])/\s*[\d\s().,:;-]*$','',p_)).strip() for p_ in paras]
    stem=re.sub(r'[ ]+',' ',"\n".join(p_ for p_ in paras if p_)).strip()
    opts=split_opts(optlines) if optlines else []
    return stem,opts,tags

if __name__=="__main__":
    p0=int(sys.argv[1]) if len(sys.argv)>1 else 9
    p1=int(sys.argv[2]) if len(sys.argv)>2 else len(d)
    outp=sys.argv[3] if len(sys.argv)>3 else OUT
    recs,log=main(p0,p1)
    out=[]
    skip=set()
    for r in recs:
        if r.get("pre") and id(r["pre"]) not in skip:
            if not build(r)[1] and build(r["pre"])[1]:
                r["extra"]=[l for l in r["pre"]["lines"] if l["eng"]]; skip.add(id(r["pre"])); log.append(("merged-pre",r["ref"],r["page"]))
    for r in recs:
        if id(r) in skip: continue
        stem,opts,tags=build(r,r.get("extra"))
        if sum(1 for o in opts if re.search(r'[A-Za-z0-9]',o))<=1: opts=[]
        if len(re.findall(r'[A-Za-z]{3,}',stem))<2:
            log.append(("dropped-hindi-only",r["ref"],r["page"],stem[:30])); continue
        ans=r["ans"] if r["ans"] in "abcd" and r["ans"] else "?"
        out.append(dict(src="y33m",ref=r["ref"],page=r["page"],tags=" / ".join(dict.fromkeys(tags)),lang="en",stem=stem,opts=opts,ans=ans,expl=""))
    with open(outp,"w",encoding="utf-8") as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
    print(len(out),"records")
    json.dump(log,open(outp+".log","w"))
    print(collections.Counter(x[0] for x in log))









