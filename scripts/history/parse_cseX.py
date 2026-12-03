import re,io,json,random,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
t=io.open('txt_cseX.txt',encoding='utf-8').read()
parts=re.split(r'=====PAGE (\d+)=====',t)
lines=[]
for i in range(1,len(parts),2):
    p=int(parts[i]); body=parts[i+1].split('\n')
    first=True
    for l in body:
        s=l.replace('\u200b','').replace('\u200c','').replace('\u200d','').replace('\u00a0',' ').rstrip()
        if 't.me' in s: continue
        if first and re.fullmatch(r'\s*\d{1,3}\s*',s): first=False; continue
        if s.strip()=='' : continue
        first=False
        m=re.search(r'(\S)\s+(Ans[.:]\s*[A-Da-d*](?:\s|$).*)$',s)
        if m and not re.match(r'^\s*Ans',s):
            lines.append((p,s[:m.start(2)].rstrip())); lines.append((p,m.group(2)))
        else: lines.append((p,s))
MOJ=[('â€•','“'),('â€–','”'),('â€—','‘'),('â€˜','’'),('â€™','’'),('â€œ','“'),('â€\x9d','”'),('â€"','–'),('â†’','→'),('ï‚·',''),('ï‚§',''),('ï‚',''),('\uf0b7',''),('\uf0a7',''),('„','‘'),('‟','’'),('‗','‘'),('•',''),('―','“'),('‖','”')]
def clean(s):
    for a,b in MOJ: s=s.replace(a,b)
    s=re.sub(r'(?<=\w)‘(?=\w)','’',s)
    s=re.sub(r'(?<=s)‘(?=\s)','’',s)
    s=re.sub(r'\s+',' ',s).strip()
    return s
N=len(lines)
optre=[re.compile(r'^\s*%s\.\s*(.*)$'%x) for x in 'ABCD']
ansre=re.compile(r'^\s*Ans[.:]?\s*\(?([A-Da-d*])(?![A-Za-z])')
numre=re.compile(r'^\s*(\d{1,3})\.\s*(.*)$')
ansidx=[i for i,(p,s) in enumerate(lines) if ansre.match(s)]
optre_l=[re.compile(r'^\s*\(?%s\)\s*(.*)$'%x) for x in 'abcd']
def last_cluster_r(a,b,R):
    best=None
    for i in range(a,b):
        if R[0].match(lines[i][1]):
            pos=[i];j=i+1
            for k in (1,2,3):
                while j<b and not R[k].match(lines[j][1]): j+=1
                if j<b: pos.append(j); j+=1
                else: break
            if len(pos)==4: best=pos
    return best
def last_cluster(a,b):
    u=last_cluster_r(a,b,optre); l=last_cluster_r(a,b,optre_l)
    if u and l: return (l,optre_l) if l[0]>u[0] else (u,optre)
    if u: return (u,optre)
    if l: return (l,optre_l)
    return None
recs=[];exp=1;prev=0;unl=[];flags=[];carry=None
segs=[]
for n_,ai in enumerate(ansidx):
    segs.append((prev,ai)); prev=ai+1
for si,(a,b) in enumerate(segs):
    # question start
    cand=None
    for i in range(a,b):
        m=numre.match(lines[i][1])
        if m and int(m.group(1))==exp: cand=i;break
    if cand is None:
        for i in range(a,b):
            m=numre.match(lines[i][1])
            if m and exp<int(m.group(1))<=exp+3: cand=i;break
    if cand is None:
        flags.append(('nostart',exp,lines[b][0])); continue
    qn=int(numre.match(lines[cand][1]).group(1)); exp=qn+1
    page=lines[cand][0]
    lc=last_cluster(cand+1,b)
    labelled=True
    if lc is not None: pos,OR=lc
    else:
        labelled=False
        # unlabelled: last 4 lines before Ans are options
        pos=[b-4,b-3,b-2,b-1]; unl.append(qn)
    stem_lines=[lines[cand][1]]+[lines[i][1] for i in range(cand+1,pos[0])]
    stem_lines[0]=numre.match(stem_lines[0]).group(2)
    head=None;sl2=[]
    for s in stem_lines:
        m=re.fullmatch(r'\s*CSE\s*(\d{4})\s*',s)
        if m: head=m.group(1); continue
        sl2.append(s)
    stem_lines=sl2
    opts=[]
    bounds=pos+[b]
    for k in range(4):
        seg=[lines[bounds[k]][1]]+[lines[i][1] for i in range(bounds[k]+1,bounds[k+1])]
        if labelled: seg[0]=OR[k].match(seg[0]).group(1)
        opts.append(clean(' '.join(seg)))
    ans=ansre.match(lines[b][1]).group(1).lower()
    if ans=='*': ans='?'
    # notes: from b+1 to start of next question (next seg's cand)
    na=segs[si+1] if si+1<len(segs) else (b+1,N)
    nc=None
    for i in range(na[0],na[1]):
        m=numre.match(lines[i][1])
        if m and int(m.group(1))==exp: nc=i;break
    if nc is None:
        for i in range(na[0],na[1]):
            m=numre.match(lines[i][1])
            if m and exp<int(m.group(1))<=exp+3: nc=i;break
    if nc is None: nc=na[0] if si+1>=len(segs) else na[1]
    notes=[lines[i][1] for i in range(b+1,nc)]
    tag='';stem_clean=[]
    ypat=re.compile(r'\[\s*((?:19|20)?\d{2})\s*(-\s*I+)?\s*\]')
    for s in stem_lines:
        s2=s
        mm=ypat.search(s2)
        if mm and not tag:
            y=mm.group(1); y=('19'+y) if len(y)==2 else y
            tag='CSE '+y+((mm.group(2) or '').replace(' ',''))
            s2=(s2[:mm.start()]+' '+s2[mm.end():]).strip()
        if tag:
            for m3 in list(ypat.finditer(s2)):
                y3=m3.group(1); y3=('19'+y3) if len(y3)==2 else y3
                if 'CSE '+y3+((m3.group(2) or '').replace(' ',''))==tag:
                    s2=(s2[:m3.start()]+' '+s2[m3.end():]).strip()
        if s2.strip(): stem_clean.append(s2)
    if not tag and head: tag='CSE '+head
    if not tag and carry: tag='CSE '+carry
    out=[]
    for s in stem_clean:
        s=clean(s)
        if not s: continue
        if out and not re.match(r'^(\d+\.|[IVX]+\.|\(?[a-dA-D1-9]\)|[A-D]\.|List|Select|Which|Choose|Codes?|Statement|Assertion|Reason|Consider|Of the|How many|Match|Code)',s) and not re.search(r'[:?.]$',out[-1]):
            out[-1]+=' '+s
        else: out.append(s)
    stem='\n'.join(out)
    nl=[]
    for s in notes:
        mh=re.fullmatch(r'\s*CSE\s*(\d{4})\s*',s)
        if mh: carry=mh.group(1)
        s=clean(s)
        if not s or re.fullmatch(r'CSE\s*\d{4}',s) or re.match(r'^Refer Q',s,re.I): continue
        nl.append(s)
    ex=re.sub(r'\s+',' ',' '.join(nl))
    if len(ex)>700:
        cut=ex[:700]; k=max(cut.rfind('. '),cut.rfind('? '))
        ex=cut[:k+1] if k>300 else cut[:cut.rfind(' ')]
    recs.append({"src":"cseX","ref":str(qn),"page":page,"tags":tag,"lang":"en","stem":stem,"opts":opts,"ans":ans,"expl":ex})
PATCH={
 '167':"Match List-I with List-II and select the correct answer using the codes given below the lists:\nList-I\nA. Moplah revolt\nB. Pabna revolt\nC. Eka movement\nD. Birsa Munda revolt\nList-II\n1. Kerala\n2. Bihar\n3. Bengal\n4. Awadh\nCodes:",
 '187':"Match List-I with List-II and select the correct answer using the codes given below the lists:\nList-I\nA. Shyamji Krishna Varma\nB. Madame Bhikaji Cama\nC. Annie Besant\nD. Aurobindo Gosh\nList-II\n1. Bande Mataram\n2. Indian Sociologist\n3. The Talwar\n4. Commonwealth",
 '302':"Match List-I with List-II and select the correct answer using the code given below the Lists:\nList-I (Author)\nA. Bankimchandra\nB. Dinabandhu Mitra\nC. Premchand\nList-II (Work)\n1. Shatranj ke Khilari\n2. Debi Chaudhurani\n3. Nil-Darpan\n4. Chandrakanta\nCodes",
 '259':"Which of the following pairs are correctly matched?\nList-I (Period) | List-II\n1. AD 1767-69 | First Anglo-Maratha War\n2. AD 1790-92 | Third Mysore War\n3. AD 1824-26 | First Anglo-Burmese War\n4. AD 1845-46 | Second Sikh War\nSelect the correct answer using the codes given below:",
 '276':"Which of the following pairs are correctly matched?\nMovement/Satyagraha | Person Actively Associated with\n1. Champaran | Rajendra Prasad\n2. Ahmedabad Mill Workers | Morarji Desai\n3. Kheda | Vallabhbhai Patel\nSelect the correct answer using the code given below:",
}
for r in recs:
    if r['ref']=='307': r['tags']='CSE 2008'; r['stem']=r['stem'].replace('[2008','').strip()
    if r['ref'] in PATCH: r['stem']=PATCH[r['ref']]
    r['expl']=re.sub(r'\s*Note ?: I have omitted.*$','',r['expl']).strip()
    r['expl']=re.sub(r'(For more info,? )?[Rr]efer\s*:?\s*Q\.?\s*[\d &,and]+(\s*for more info)?\.?','',r['expl']).strip()
    r['expl']=re.sub(r'[-]','',r['expl']); r['stem']=re.sub(r'[-]','',r['stem'])
    r['expl']=re.sub(r'\s+',' ',r['expl'])
with io.open('raw/cseX.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(recs),'flags',flags,'unlabelled',unl)
nums=[int(r['ref']) for r in recs]
print('max',max(nums),'missing',[n for n in range(1,max(nums)+1) if n not in set(nums)])
print('notag',[r['ref'] for r in recs if not r['tags']])
print('ans?',sum(r['ans']=='?' for r in recs))
print('odd', [(r['ref'],len(r['stem'])) for r in recs if len(r['stem'])>500 or len(r['stem'])<12 or any(len(o)>200 or not o for o in r['opts'])])
if len(sys.argv)>1:
    random.seed(int(sys.argv[1]))
    for r in random.sample(recs,int(sys.argv[2])): print(json.dumps(r,ensure_ascii=False))


