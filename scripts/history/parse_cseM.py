import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
t=open('txt_cseM.txt',encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
ZW=re.compile('[\u200b\u200c\u200d\ufeff]')
PUA=re.compile('[\uf000-\uf8ff]')
lines=[]
for i in range(1,len(pages),2):
    n=int(pages[i]); first=True
    for l in pages[i+1].split('\n'):
        l=ZW.sub('',l).replace('\xa0',' ')
        s=l.strip()
        if not s: continue
        if first and re.fullmatch(r'\d+',s): first=False; continue
        first=False
        if 't.me' in s: continue
        l=PUA.sub('',l)
        lines.append([n,l.strip()])
start=[k for k,(n,l) in enumerate(lines) if n>=4][0]
lines=lines[start:]
# merge lone 'N.' lines with the next line
out=[];k=0
while k<len(lines):
    n,l=lines[k]
    if re.fullmatch(r'\d+\s*\.',l) and k+1<len(lines) and lines[k+1][0]==n and int(l.strip(' .'))<=6 and len(out) and not re.match(r'^\d+\.',lines[k+1][1]):
        out.append([n,l.strip()+' '+lines[k+1][1]]); k+=2
    else:
        out.append([n,l]); k+=1
lines=out
def fix(s):
    s=s.replace('\u2018',"'").replace('\u2019',"'")
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'(?<=[a-z])- (?=[a-z])','-',s)
    s=re.sub(r'\s*\[(19|20)\d\d\]\s*$','',s)
    return s
yearre=re.compile(r'^(19|20)\d\d$')
MARK=re.compile(r'^\(?([A-Da-d])\s*[\.\)]\s*(.*)$')
exp=1; qs=[]; years=[]
for k,(n,l) in enumerate(lines):
    if yearre.match(l): years.append((k,l))
    m=re.match(r'^(\d+)\s*\.\s*(.*)$',l)
    if m and int(m.group(1))==exp:
        ok=False
        for j in range(k+1,min(k+60,len(lines))):
            lj=lines[j][1]
            if MARK.match(lj) and lj[0] in 'Aa(': ok=True;break
            if re.match(r'^Ans',lj): break
        if ok: qs.append((k,exp,n)); exp+=1
print('questions found',len(qs),'last',exp-1)
def year_at(k):
    y=''
    for kk,v in years:
        if kk<=k: y=v
    return y
STARTKW=re.compile(r'^(\d+\s*[\.\)]\s|[A-D]\s*[\.\)]\s|\(?[ivx]+\)|\([a-d]\)|Select|Codes?\b|Choose|List|Assertion|Reason|Statement|Match|Consider|Which of the|Of these|Using|Use the|Answer|In the context)')
recs=[]
for qi,(k,num,pg) in enumerate(qs):
    end=qs[qi+1][0] if qi+1<len(qs) else len(lines)
    blk=lines[k:end]
    ai=next((j for j,(n,l) in enumerate(blk) if re.match(r'^Ans\b',l)),None)
    if ai is None: print('NO ANS',num); continue
    # options: scan backward
    need='D'; pos={}
    for j in range(ai-1,-1,-1):
        m=MARK.match(blk[j][1]) if j>0 or True else None
        if m and m.group(1).upper()==need and not (j==0):
            pos[need]=j
            if need=='A': break
            need=chr(ord(need)-1)
    if len(pos)<4: print('OPTS?',num,pos); 
    if 'A' not in pos: continue
    oa=pos['A']
    first=re.sub(r'^\d+\s*\.\s*','',blk[0][1])
    stl=[first]+[blk[j][1] for j in range(1,oa)]
    stem=[];prevlen=999
    for s in stl:
        if not s: continue
        newline = not stem or STARTKW.match(s) or prevlen<64
        if newline: stem.append(s)
        else: stem[-1]+=' '+s
        prevlen=len(s)
    stem='\n'.join(fix(x) for x in stem if x)
    # options
    opts=[]
    bounds=[pos[c] for c in 'ABCD' if c in pos]+[ai]
    for bi in range(len(bounds)-1):
        seg=[blk[j][1] for j in range(bounds[bi],bounds[bi+1])]
        seg[0]=MARK.match(seg[0]).group(2)
        opts.append(fix(' '.join(seg)))
    al=blk[ai][1]
    m=re.match(r'^Ans\s*[\.:]?\s*\(?([A-Da-d])\)?(\W|$)',al)
    ans=m.group(1).lower() if m else '?'
    if not m: print('ANS?',num,al)
    notes=[blk[j][1] for j in range(ai+1,len(blk))]
    while notes and yearre.match(notes[-1]): notes.pop()
    ex=fix(' '.join(notes))
    if len(ex)>700:
        cut=ex[:700]; p=cut.rfind('. ')
        ex=cut[:p+1] if p>300 else cut.rsplit(' ',1)[0]
    recs.append(dict(src='cseM',ref=str(num),page=pg,tags=('CSE '+year_at(k)) if year_at(k) else '',lang='en',stem=stem,opts=opts,ans=ans,expl=ex))
def merge_ab(stem):
    L=stem.split('\n'); o=[]; i=0
    while i<len(L):
        if re.match(r'^[A-D]\.\s',L[i]) and i+1<len(L) and re.match(r'^\d\.\s',L[i+1]):
            o.append(L[i]+' | '+L[i+1]); i+=2
        else: o.append(L[i]); i+=1
    return '\n'.join(o)
def merge_pairs(stem):
    L=stem.split('\n'); mid=L[1:-1]
    mm=[' | '.join(mid[i:i+2]) for i in range(0,len(mid),2)]
    return '\n'.join([L[0]]+mm+[L[-1]])
HDR='Match List-I with List-II and select the correct answer using the codes given below the lists:'
OVR={
 '121':HDR+'\nList-I | List-II\nA. Iqta | 1. Marathas\nB. Jagir | 2. Delhi Sultans\nC. Amaram | 3. Mughals\nD. Mokasa | 4. Vijayanagara\nCodes',
 '124':'Match List-I with List-II and select the correct answer using the codes given below the list:\nList-I | List-II\nA. Land allotted to big feudal landlords | 1. Jagirdari System\nB. Land allotted to revenue farmers of rent collectors | 2. Ryotwari System\nC. Land allotted to each peasant with the right to sublet, mortgage transfer, gift or sell | 3. Mahalwari System\nD. Revenue settlements made at village level | 4. Zamindari System\nCodes',
 '129':HDR+'\nList-I (Bhakti Saint) | List-II (Profession)\nA. Namdev | 1. Barber\nB. Kabir | 2. Weaver\nC. Ravidas | 3. Tailor\nD. Sena | 4. Cobbler\nCodes',
}
for r in recs:
    if r['ref'] in ('31','34','38','49','61'): r['stem']=merge_ab(r['stem'])
    if r['ref'] in ('106','160'):
        L=r['stem'].split('\n'); r['stem']='\n'.join([L[0],L[1]+' | '+L[2]]+L[3:]); r['stem']=merge_ab(r['stem'])
    if r['ref'] in ('68','172','175','198'): r['stem']=merge_pairs(r['stem'])
    if r['ref'] in OVR: r['stem']=OVR[r['ref']]
    r['opts']=[o.replace(' is 1 false',' is false') for o in r['opts']]
with open('raw/cseM.jsonl','w',encoding='utf8') as f:
    for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),'records; ans?',sum(r['ans']=='?' for r in recs))
print('opts!=4',[(r['ref'],len(r['opts'])) for r in recs if len(r['opts'])!=4])


