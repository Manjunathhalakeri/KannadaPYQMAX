import re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
def parse(text):
    ents=[];cur=None;head=[]
    for ln in text.replace('\r\n','\n').split('\n'):
        if ln.startswith('=== '):
            cur={'h':ln,'lines':[]};ents.append(cur)
        elif cur is not None: cur['lines'].append(ln)
        elif ln.strip(): head.append(ln)
    return head,ents
def struct(e):
    L=[l for l in e['lines']]
    while L and L[-1]=='': L.pop()
    kinds=[]
    for l in L:
        if re.match(r'\([A-D]\) ',l): kinds.append(l[1])
        elif l.startswith('ANS: '): kinds.append('ANS')
        elif l[:3] in('E: ','T: ','S: '): kinds.append(l[:2])
        else: kinds.append('s')
    return L,kinds
for stem in ['46_e','46_f','46_g','49_a','49_b']:
    src=open(f'{SP}\\m07\\src_{stem}.txt',encoding='utf-8').read()
    ch=sorted(glob.glob(f'{SP}\\k07\\src_{stem}_*.txt'))
    kn=''.join(open(c,encoding='utf-8').read().replace('\r\n','\n') for c in ch)
    sh,se=parse(src);kh,ke=parse(kn)
    errs=[]
    if len(sh)!=len(kh): errs.append(f'heading count {len(sh)} vs {len(kh)}')
    if len(se)!=len(ke): errs.append(f'entries {len(se)} vs {len(ke)}')
    for a,b in zip(se,ke):
        if a['h']!=b['h']: errs.append('hdr '+a['h'])
        la,ka=struct(a);lb,kb=struct(b)
        if ka!=kb: errs.append(f"struct {a['h']}: {ka} vs {kb}")
        opts={l[1]:l[4:] for l in lb if re.match(r'\([A-D]\) ',l)}
        for l in lb:
            if l.startswith('ANS: '):
                m=re.match(r'ANS: \(([A-D])\) (.*)$',l)
                if not m or opts.get(m.group(1))!=m.group(2): errs.append('ANS mismatch '+a['h'])
                ma=re.match(r'ANS: \(([A-D])\)',la[ka.index('ANS')])
                if not m or m.group(1)!=ma.group(1): errs.append('ANS letter '+a['h'])
        # T labels
        for x,y in zip(la,lb):
            if x.startswith('T: '):
                lx=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',x);ly=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',y)
                if lx!=ly: errs.append('T labels '+a['h'])
                if x.count(' || ')!=y.count(' || '): errs.append('T sep '+a['h'])
        for x,y in zip(la,lb):
            if y.count('**')<x.count('**'): errs.append(f"bold count {a['h']}: {x[:12]} {x.count('**')} vs {y.count('**')}")
            if sorted(re.findall(r'Q\{\{[^}]*\}\}',x))!=sorted(re.findall(r'Q\{\{[^}]*\}\}',y)): errs.append('Qref '+a['h'])
            if x.count('!!')!=y.count('!!'): errs.append('!! '+a['h'])
        for l in lb:
            for m in re.finditer(r'\(([A-D])\)',l):
                if not (m.start()==0 or l.startswith('ANS: ') or l.startswith('ಪ್ರತಿಪಾದನೆ (A)') or l.startswith('ಕಾರಣ (R)') or ('('+m.group(1)+')') in ' '.join(la)): errs.append(f"stray ({m.group(1)}) in {a['h']}: {l[:30]}")
    if '\u2014' in kn or '\u2013' in kn: errs.append('dash')
    nl=kn.count('\n\n')
    print(stem,len(ch),'chunks, entries',len(ke),'/',len(se),'errs',len(errs))
    for e in errs[:40]: print('  ',e)


