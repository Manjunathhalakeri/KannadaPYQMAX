import sys,re,glob,os
SP=sys.argv[1]
stems=["51_j","52_a","52_b","52_c","52_d","52_e"]
def entries(text):
    ents=[];cur=None;head=[]
    for ln in text.split("\n"):
        ln=ln.rstrip("\r")
        if ln.startswith("=== "):
            cur=[ln];ents.append(cur)
        elif cur is not None: cur.append(ln)
        else: head.append(ln)
    for e in ents:
        while e and e[-1]=="": e.pop()
    return head,ents
tot=0
for s in stems:
    src=open(f"{SP}\\m08\\src_{s}.txt",encoding="utf-8").read()
    files=sorted(glob.glob(f"{SP}\\k08\\src_{s}_*.txt"))
    kn="\n".join(open(f,encoding="utf-8").read() for f in files)
    h1,e1=entries(src);h2,e2=entries(kn)
    ok=len(e1)==len(e2)
    print(s,len(files),"chunks",len(e1),len(e2),"OK" if ok else "COUNT MISMATCH")
    tot+=len(e2)
    if [x for x in h1 if x.startswith('#')] and not any(x.startswith('#') for x in h2): print(" heading missing")
    for a,b in zip(e1,e2):
        if a[0]!=b[0]: print(" header diff",a[0],b[0])
        def kinds(e):
            return [l[:3] if re.match(r'^\([A-D]\) ',l) else l[:3] for l in e[1:]]
        def sig(e):
            r=[]
            for l in e[1:]:
                if re.match(r'^\([A-D]\) ',l): r.append(l[:3])
                elif l.startswith(('ANS: ','E: ','S: ','T: ')): r.append(l[:3])
                else: r.append('stem')
            return r
        if sig(a)!=sig(b): print(" structure diff",a[0],sig(a),sig(b))
        opts={l[1]:l[4:] for l in b if re.match(r'^\([A-D]\) ',l)}
        for l in b:
            if l.startswith("ANS: "):
                m=re.match(r'ANS: \(([A-D])\) (.*)$',l)
                if not m or opts.get(m.group(1))!=m.group(2): print(" ANS mismatch",b[0])
        for l in b:
            body=l if not re.match(r'^\([A-D]\) ',l) else l[4:]
            if re.search(r'\([A-D]\)',body) and not l.startswith("ANS"): print(" stray (X)",b[0],l[:60])
            if '\u2014' in l or '\u2013' in l: print(" dash",b[0])
        ta=[l for l in a if l.startswith("T: ")];tb=[l for l in b if l.startswith("T: ")]
        for x,y in zip(ta,tb):
            lx=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',x);ly=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',y)
            if lx!=ly or x.count(" || ")!=y.count(" || "): print(" T labels diff",b[0])
        if a.__len__()!=b.__len__(): print(" linecount",a[0])
        # bold parity & !! parity
        for x,y in zip(a[1:],b[1:]):
            if y.count("**")%2: print(" odd bold",b[0])
            if x.count("!!")!=y.count("!!"): print(" !! diff",b[0])
            if re.findall(r'Q\{\{\w+\}\}',x)!=re.findall(r'Q\{\{\w+\}\}',y): print(" Q ref diff",b[0])
print("total entries",tot)
