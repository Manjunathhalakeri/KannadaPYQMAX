import re,sys,glob,os
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
stems=['src_263_a','src_263_b','src_263_c','src_264_a']
tot=0
for st in stems:
    src=open(f'{SP}/m26/{st}.txt',encoding='utf-8').read().split('\n')
    files=sorted(glob.glob(f'{SP}/k26/{st}_[0-9][0-9].txt'))
    kn=[]
    for f in files:
        kn+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
    while kn and kn[-1]=='': kn.pop()
    while src and src[-1]=='': src.pop()
    print(st,len(files),'chunks; src lines',len(src),'kn lines',len(kn))
    if len(src)!=len(kn): print('  LINE COUNT MISMATCH')
    n=min(len(src),len(kn))
    for i in range(n):
        s,k=src[i],kn[i]
        if s.startswith('=== '):
            if s!=k: print('  HDR',i+1,s,'|',k)
            else: tot+=1
        elif s=='' :
            if k!='': print('  BLANK',i+1)
        else:
            m=re.match(r'^(### |## |\(A\) |\(B\) |\(C\) |\(D\) |ANS: |E: |S: |T: )',s)
            pk=re.match(r'^(### |## |\(A\) |\(B\) |\(C\) |\(D\) |ANS: |E: |S: |T: )',k)
            if (m.group(1) if m else None)!=(pk.group(1) if pk else None): print('  PREFIX',i+1,s[:30],'|',k[:30])
            if s.count('**')!=k.count('**'): print('  BOLD',i+1,s.count('**'),k.count('**'),k[:40])
            if s.count('!!')!=k.count('!!'): print('  !!',i+1)
            if s.startswith('T: '):
                a=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',s); b=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',k)
                if a!=b: print('  TIPS',i+1,a,b)
                if s.count(' || ')!=k.count(' || '): print('  SEP',i+1)
            if re.search(r'\{\{',s) and re.findall(r'Q\{\{[^}]*\}\}',s)!=re.findall(r'Q\{\{[^}]*\}\}',k): print('  QREF',i+1)
            if re.search(r'[\u2014]',k): print('  EMDASH',i+1)
            if re.search(r'\([A-D]\)',k) and not re.match(r'^(\([A-D]\) |ANS: )',k) : print('  PAREN-LETTER',i+1,k[:50])
            if re.search(r'\([A-D]\)',k[4:]) and re.match(r'^(\([A-D]\) |ANS: \([A-D]\) )',k) and re.search(r'\([A-D]\)',k[8:]): print('  PAREN-LETTER2',i+1)
        # ANS check
    opts={}
    for k in kn:
        mo=re.match(r'^\(([A-D])\) (.*)$',k)
        if mo: opts[mo.group(1)]=mo.group(2)
        ma=re.match(r'^ANS: \(([A-D])\) (.*)$',k)
        if ma:
            if opts.get(ma.group(1))!=ma.group(2): print('  ANS MISMATCH',k[:60])
            opts={}
    # digit check: Kannada digits
    txt='\n'.join(kn)
    if re.search(r'[\u0CE6-\u0CEF]',txt): print('  KANNADA DIGITS')
print('headers ok',tot)
