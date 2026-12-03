import re,sys,glob
SP=sys.argv[1]
for stem in ['a','b','c','d']:
    src=open(f'{SP}/m07/src_41_{stem}.txt',encoding='utf-8').read().split('\n')
    chunks=sorted(glob.glob(f'{SP}/k07/src_41_{stem}_*.txt'))
    out=[]
    for c in chunks:
        t=open(c,encoding='utf-8').read()
        if not t.endswith('\n\n'): print('chunk end not blank',c)
        out+=t.split('\n')
    def cnt(L,p): return sum(1 for l in L if l.startswith(p))
    for p in ['=== ','ANS: ','(A) ','(B) ','(C) ','(D) ','E: ','T: ','S: ','### ']:
        if cnt(src,p)!=cnt(out,p): print(stem,'MISMATCH',p,cnt(src,p),cnt(out,p))
    # headers identical
    if [l for l in src if l.startswith('=== ')]!=[l for l in out if l.startswith('=== ')]: print(stem,'header diff')
    # ANS vs option
    opts={}
    for l in out:
        m=re.match(r'^\(([A-D])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
        if l.startswith('=== '): opts={}
        m=re.match(r'^ANS: \(([A-D])\) (.*)$',l)
        if m and opts.get(m.group(1))!=m.group(2): print(stem,'ANS mismatch',l)
    # T labels
    st=[re.findall(r'\*\*(?:Mnemonic|Elimination|Special point):\*\*|\|\|',l) for l in src if l.startswith('T: ')]
    ot=[re.findall(r'\*\*(?:Mnemonic|Elimination|Special point):\*\*|\|\|',l) for l in out if l.startswith('T: ')]
    if st!=ot: print(stem,'T labels differ')
    # stray (A)-(D), em dash, Q refs, bold counts
    for i,l in enumerate(out):
        if re.search(r'\([A-D]\)',l) and not re.match(r'^\([A-D]\) ',l) and not l.startswith('ANS:'): print(stem,'stray',l[:80])
        if '—' in l: print('emdash',l[:60])
    if sorted(re.findall(r'Q\{\{\w+\}\}','\n'.join(src)))!=sorted(re.findall(r'Q\{\{\w+\}\}','\n'.join(out))): print(stem,'Q refs')
    if '\n'.join(src).count('**')!=0 and abs('\n'.join(src).count('**')-'\n'.join(out).count('**'))>0: print(stem,'bold count',  '\n'.join(src).count('**'),'\n'.join(out).count('**'))
    if '\n'.join(src).count('!!')!='\n'.join(out).count('!!'): print(stem,'!! count',  '\n'.join(src).count('!!'),'\n'.join(out).count('!!'))
    # line count of E/S lines per entry order
    def seq(L): return [l[:3] for l in L if l[:3] in ('E: ','S: ','T: ','ANS')]
    if seq(src)!=seq(out): print(stem,'line seq differ')
    # blank lines
    if sum(1 for l in src if l=='')!=sum(1 for l in out if l==''): print(stem,'blank count',sum(1 for l in src if l==''),sum(1 for l in out if l==''))
    print(stem,'checked',len(chunks),'chunks')
