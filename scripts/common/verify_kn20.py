import sys
sys.stdout.reconfigure(encoding='utf-8')
import re,glob,sys,os
SP=sys.argv[1]
stems=['201_c','202_a','202_b']
tot=0
def kind(l):
    if l.startswith('=== '): return 'H'
    if l.startswith('### ') or l.startswith('## '): return 'T#'
    if re.match(r'^\([A-D]\) ',l): return l[:3]
    for p in ('ANS: ','E: ','S: ','T: '): 
        if l.startswith(p): return p.strip()
    return 'L' if l.strip() else 'B'
for s in stems:
    src=open(f'{SP}/m20/src_{s}.txt',encoding='utf-8').read().split('\n')
    files=sorted(glob.glob(f'{SP}/k20/src_{s}_[0-9][0-9].txt'))
    # fix trailing blank for non-final chunks
    for i,f in enumerate(files):
        t=open(f,encoding='utf-8').read()
        if i<len(files)-1 and not t.endswith('\n\n'):
            t=t.rstrip('\n')+'\n\n'; open(f,'w',encoding='utf-8',newline='\n').write(t)
        if i==len(files)-1 and t.endswith('\n\n'):
            t=t.rstrip('\n')+'\n'; open(f,'w',encoding='utf-8',newline='\n').write(t)
    kn=''.join(open(f,encoding='utf-8').read() for f in files).split('\n')
    print(s,len(files),'chunks, lines src',len(src),'kn',len(kn))
    ks=[kind(l) for l in src]; kk=[kind(l) for l in kn]
    # strip trailing empties
    while ks and ks[-1]=='B': ks.pop()
    while kk and kk[-1]=='B': kk.pop()
    if ks!=kk:
        for i,(a,b) in enumerate(zip(ks,kk)):
            if a!=b: print(' STRUCT MISMATCH line',i+1,a,b,'|',src[i][:60],'|',kn[i][:60]); break
        print(' len',len(ks),len(kk))
    n=0
    for i,(a,b) in enumerate(zip(src,kn)):
        if a.startswith('=== ') and a!=b: print(' HEADER DIFF',i+1,a,b)
        if a.startswith('=== '): n+=1
        if a.startswith('T: '):
            la=re.findall(r'\*\*(?:Mnemonic|Elimination|Special point):\*\*',a); lb=re.findall(r'\*\*(?:Mnemonic|Elimination|Special point):\*\*',b)
            if la!=lb or a.count(' || ')!=b.count(' || '): print(' T LABEL DIFF',i+1)
        if a.count('**')!=b.count('**') and (a.startswith('E: ') or a.startswith('T: ') or a.startswith('S: ')): print(' BOLD COUNT',i+1,a.count('**'),b.count('**'))
        if a.count('!!')!=b.count('!!'): print(' !! COUNT',i+1)
        if re.findall(r'Q\{\{\w+\}\}',a)!=re.findall(r'Q\{\{\w+\}\}',b): print(' Q ref',i+1)
    tot+=n
    # ANS check
    opts={}
    for l in kn:
        m=re.match(r'^\(([A-D])\) (.*)$',l)
        if m: opts[m.group(1)]=m.group(2)
        if l.startswith('=== '): opts={}
        m=re.match(r'^ANS: \(([A-D])\) (.*)$',l)
        if m and opts.get(m.group(1))!=m.group(2): print(' ANS MISMATCH',l[:70])
    for i,l in enumerate(kn):
        if re.search(r'[೦-೯]',l): print(' KANNADA DIGIT',i+1)
        if '\u2014' in l or '\u2013' in l: print(' DASH',i+1)
        if l.startswith(('E: ','S: ','T: ')) or (not re.match(r'^(\([A-D]\) |ANS: )',l)):
            if re.search(r'\([A-D]\)',l) and not l.startswith(('(A)','(B)','(C)','(D)','ANS:')): print(' CAPLETTER BRACKET',i+1,l[:50])
print('entries',tot)

