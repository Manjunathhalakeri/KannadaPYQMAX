import re,json,sys
SP=r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist"
recs=json.load(open(SP+r"\w\recs_raw.json",encoding="utf8"))
TAG=re.compile(r'(\b(19|20)\d\d\b|\b\d{2}-\d{2}\b|\((Pre|Mains?|Main|Prelim\w*|Pre\.|I|II|I & II|A\.?C\.?|M|Paper[- ]?[IV]*)\)|\bPCS\b|\bPSC\b|\bCDS\b|\bNDA\b|\bUPSC\b|\bCAPF\b|\bIAS\b|\bRAS\b|\bMPPSC\b|\bBPSC\b|\bUPPCS\b|\bRPSC\b|\bUKPSC\b|\bJPSC\b|\bHPPSC\b|\bCGPSC\b|\bTGT\b|\bPGT\b|\bUGC\b|\bNET\b|\bSSC\b|\bRO\b|\bARO\b|\bG\.S\.|\bOpt\. History\b|\bUPPSC\b|\bUPSSSC\b|\bEPFO\b|\bUDA\b|\bLDA\b|\bPET\b|\bRRB\b|\bMains\b|\bPre\b)')
ANSL=re.compile(r'^Ans\b\.?\s*:?\s*\(\s*([a-dA-D])\s*\)\s*:?\s*(.*)$')
LBL=re.compile(r'\(([a-e])\)')
def clean(s):
    s=re.sub(r'\(\s*\)','',s)
    s=re.sub(r'\s+',' ',s).strip()
    return s
def clean_opt(s):
    s=clean(s)
    m=re.match(r'^(.*?\S)\s*/\s*([^/]*)$',s)
    if m:
        left,tail=m.group(1),m.group(2)
        if tail.strip()=="" : s=left
        elif not re.search(r'[A-Za-z]{3,}',tail) and re.search(r'[\dA-Za-z]',tail) and len(tail)<=30 and not re.fullmatch(r'\d+',left.strip()) :
            s=left
    return s.strip()
def join_stem(lines):
    out=[]
    for ln in lines:
        ln=clean(ln)
        if not ln: continue
        if not out: out.append(ln); continue
        prev=out[-1]
        newl=False
        if re.fullmatch(r'(\(?[A-Ea-e1-9]\)?|[IVX]{1,4}|[ivx]{1,4})[\.\)]',prev.split('\n')[-1].strip()):
            out.append(' '+ln); continue
        if re.match(r'^(\(?\d{1,2}[\.\)]|\(?[ivx]{1,4}[\.\)]|\(?[IVX]{1,4}[\.\)]|[A-E][\.\)]|Statement|Assertion|Reason|Select|Choose|Codes?\b|List|Which of|Match|Consider|Given|Arrange|Courtesy|Note|\(?[A-E]\)|Code)',ln) and not prev.endswith(('-',',')):
            newl=True
        elif re.search(r'[\.:\?]$',prev) and re.match(r'^[A-Z\(\d]',ln):
            newl=True
        out.append(("\n" if newl else " ")+ln)
    return "".join(out)
res=[]; bad=[]; dropped=[]; dropped_info=[]
for r in recs:
    L=[clean(x) for x in r["lines"] if clean(x)]
    L=[x for x in L if not re.fullmatch(r'[\(\)\s]*',x)]
    while L and re.fullmatch(r'%d\s*[\.\)]?'%r['n'],L[0]): L=L[1:]
    if L and re.match(r'^%d\s*\.\s+\S'%r['n'],L[0]): L[0]=re.sub(r'^%d\s*\.\s+'%r['n'],'',L[0])
    ai=None
    for i,x in enumerate(L):
        if re.match(r'^\(a\)',x): ai=i; break
    if ai is None:
        for i,x in enumerate(L):
            if re.search(r'\(a\)',x): ai=i; break
    if ai is None:
        bad.append((r["n"],r["page"],"noA")); continue
    first=L[ai]
    pre=""
    mm=re.search(r'\(a\)',first)
    if mm.start()>0:
        pre=first[:mm.start()]; L[ai]=first[mm.start():]
    stem_lines=L[:ai]+([pre] if pre else [])
    optl=L[ai:]
    k=0
    for i,x in enumerate(optl):
        if LBL.search(x): k=i
    tags=[]; cont=[]
    for x in optl[k+1:]:
        if TAG.search(x) and len(x)<90: tags.append(x)
        elif tags: tags.append(x)
        else: cont.append(x)
    otxt=" ".join(optl[:k+1]+cont)
    pos=[]; start=0
    for ch in "abcde":
        m=re.compile(r'\(\s*'+ch+r'\s*\)').search(otxt,start)
        if not m and ch in "bcd":
            m=re.compile(r'(?<![\w\(])'+ch+r'\)|\(\s*'+ch+r'(?=\s)').search(otxt,start)
        if not m and ch in "cd":
            m=re.compile(r'\(\s*[a-e]\s*\)').search(otxt,start)
        if not m: break
        pos.append((ch,m.start(),m.end())); start=m.end()
    opts=[]
    for j,(ch,s,e) in enumerate(pos):
        t=otxt[e:pos[j+1][1]] if j+1<len(pos) else otxt[e:]
        opts.append(clean_opt(t))
    if len(opts)<2: bad.append((r["n"],r["page"],"fewopts")); continue
    stem=join_stem(stem_lines)
    stem=re.sub(r'\s*/\s*$','',stem)
    al=r.get("ansline","")
    m=ANSL.match(al)
    ans=m.group(1).lower() if m else "?"
    if m and m.group(2).strip() and TAG.search(m.group(2)): tags.append(m.group(2).strip())
    tags+=r.get('post',[])
    tg=[]
    for t in tags:
        t=clean(t); t=re.sub(r'\s*\(\s*$','',t); t=re.sub(r'^\((.*)\)$',r'\1',t) if t.count('(')==1 and t.endswith(')') and t.startswith('(') else t
        if t and t not in tg: tg.append(t)
    tagstr=" / ".join(tg)
    stem_ok=bool(re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{2,}',stem)) and not re.fullmatch(r'[\d\.\s\n\(\)A-E-]*',stem)
    opts_ok=not all(o=="" for o in opts) and (all(o.isdigit() for o in opts) or not all(len(o)<=2 for o in opts))
    if not stem_ok or not opts_ok:
        dropped.append((r['n'],r['page'])); dropped_info.append({'n':r['n'],'page':r['page'],'stem':stem,'opts':opts,'ans':ans}); continue
    res.append({"src":"y33a","ref":str(r["n"]),"page":r["page"],"tags":tagstr,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":""})
with open(SP+r"\raw\y33a.jsonl","w",encoding="utf8") as f:
    for x in res: f.write(json.dumps(x,ensure_ascii=False)+"\n")
print('dropped',len(dropped))
json.dump(dropped_info,open(SP+r'\w\dropped.json','w',encoding='utf8'),ensure_ascii=False)
print(len(res),"written; bad:",len(bad),bad[:20])
print("ans?",sum(1 for x in res if x["ans"]=="?"),"notags",sum(1 for x in res if not x["tags"]),"opts!=4",sum(1 for x in res if len(x["opts"])!=4))





