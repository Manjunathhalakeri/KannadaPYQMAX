import re,sys,glob,os
SP=sys.argv[1]
stems="84_i 85_a 85_b 85_c 85_d 85_e 85_f 89_a 89_b".split()
tot=0
def entries(text):
    ents=[];cur=None;pre=[]
    for ln in text.split("\n"):
        if ln.startswith("=== "):
            cur=[ln];ents.append(cur)
        elif cur is not None: cur.append(ln)
        else: pre.append(ln)
    return pre,ents
for s in stems:
    src=open(f"{SP}/m10/src_{s}.txt",encoding="utf-8").read().replace("\r\n","\n")
    files=sorted(glob.glob(f"{SP}/k10/src_{s}_??.txt"))
    kn="\n".join(open(f,encoding="utf-8").read().replace("\r\n","\n").rstrip("\n")+"\n" for f in files)
    p1,e1=entries(src); p2,e2=entries(kn)
    tot+=len(e2)
    if len(e1)!=len(e2): print(s,"ENTRY COUNT",len(e1),len(e2))
    if len([x for x in p1 if x.startswith('#')])!=len([x for x in p2 if x.startswith('#')]): print(s,"heading mismatch")
    for a,b in zip(e1,e2):
        if a[0]!=b[0]: print(s,"HEADER",a[0],b[0]);continue
        id=a[0]
        def cl(e): 
            e=[x for x in e if x!=""]
            return e
        A=cl(a);B=cl(b)
        if len(A)!=len(B): print(id,"line count",len(A),len(B))
        pa=[re.match(r'^(\([A-D]\) |ANS: |E: |S: |T: )',x).group(1) if re.match(r'^(\([A-D]\) |ANS: |E: |S: |T: )',x) else '-' for x in A]
        pb=[re.match(r'^(\([A-D]\) |ANS: |E: |S: |T: )',x).group(1) if re.match(r'^(\([A-D]\) |ANS: |E: |S: |T: )',x) else '-' for x in B]
        if pa!=pb: print(id,"line kind seq differ",pa,pb)
        opts={}
        for x in B:
            m=re.match(r'^\(([A-D])\) (.*)$',x)
            if m: opts[m.group(1)]=m.group(2)
            m=re.match(r'^ANS: \(([A-D])\) (.*)$',x)
            if m:
                if opts.get(m.group(1))!=m.group(2): print(id,"ANS text mismatch")
        # stray (A)-(D)
        for x in B[1:]:
            if re.match(r'^(\([A-D]\) |ANS: )',x): continue
            if re.search(r'\([A-D]\)',x) and not x.startswith(("ಪ್ರತಿಪಾದನೆ (A)","ಕಾರಣ (R)")):
                print(id,"stray (X):",x[:60])
        # T labels
        ta=[x for x in A if x.startswith("T: ")];tb=[x for x in B if x.startswith("T: ")]
        if ta and tb:
            la=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',ta[0]);lb=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',tb[0])
            if la!=lb or ta[0].count(" || ")!=tb[0].count(" || "): print(id,"T labels",la,lb)
        for x in B:
            if x.count("**")%2: print(id,"odd bold",x[:50])
        qa=sorted(re.findall(r'Q\{\{.*?\}\}',"\n".join(A)));qb=sorted(re.findall(r'Q\{\{.*?\}\}',"\n".join(B)))
        if qa!=qb: print(id,"Q refs")
        if re.search(r'[\u2014]',"\n".join(B)): print(id,"emdash")
        if re.search(r'\([A-D]\)\s*\)|\(\s*[A-D]\s*\)\s*$',"") : pass
        # bold count compare
        if abs("\n".join(A).count("**")-"\n".join(B).count("**"))>0 and False: pass
        ba=sum(x.count("**") for x in A if x[:2] in("E:","S:","T:"));bb=sum(x.count("**") for x in B if x[:2] in("E:","S:","T:"))
        if bb<ba*0.7: print(id,"bold count low",ba,bb)
    print(s,"files",len(files),"entries",len(e2))
print("total",tot)
