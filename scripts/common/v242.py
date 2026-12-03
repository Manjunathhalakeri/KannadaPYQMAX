import re,glob,sys,os
SP=sys.argv[1]
bad=0
for s in 'bcd':
    src=open(f'{SP}/m24/src_242_{s}.txt',encoding='utf-8').read()
    files=sorted(glob.glob(f'{SP}/k24/src_242_{s}_*.txt'))
    out=''
    for f in files:
        t=open(f,encoding='utf-8').read()
        t2=t.lstrip('\n')
        t2=t2.rstrip('\n')+'\n'
        if t2!=t: open(f,'w',encoding='utf-8',newline='\n').write(t2)
        out+=t2+'\n'
    def parse(txt):
        ents=[];cur=None
        for l in txt.split('\n'):
            if l.startswith('=== '):
                cur=[l];ents.append(cur)
            elif cur is not None: cur.append(l)
        return ents
    se=parse(src); ke=parse(out)
    print(s,len(se),len(ke),len(files))
    if len(se)!=len(ke): bad+=1; continue
    for a,b in zip(se,ke):
        if a[0]!=b[0]: print('hdr',a[0],b[0]); bad+=1
        def cls(l):
            if re.match(r'^\([A-D]\) ',l): return 'o'
            for p in ('ANS: ','E: ','S: ','T: '): 
                if l.startswith(p): return p
            return 'x' if l.strip() else ''
        ca=[cls(l) for l in a]; cb=[cls(l) for l in b]
        # compare counts of each class
        from collections import Counter
        if Counter(ca)!=Counter(cb) : print('count mismatch',a[0],Counter(ca),Counter(cb)); bad+=1
        opts={l[1]:l[4:] for l in b if re.match(r'^\([A-D]\) ',l)}
        for l in b:
            if l.startswith('ANS: '):
                m=re.match(r'ANS: \(([A-D])\) (.*)$',l)
                if not m or opts.get(m.group(1))!=m.group(2): print('ANS mismatch',a[0]); bad+=1
                sa=[x for x in a if x.startswith('ANS: ')][0]
                if sa[:8]!=l[:8]: print('ANS letter',a[0]); bad+=1
        tb=[x for x in b if x.startswith('T: ')]; ta=[x for x in a if x.startswith('T: ')]
        for x,y in zip(ta,tb):
            lx=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',x); ly=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',y)
            if lx!=ly or x.count(' || ')!=y.count(' || '): print('T mismatch',a[0]); bad+=1
        full='\n'.join(b)
        if full.count('**')%2: print('odd bold',a[0]); bad+=1
        if '—' in full: print('emdash',a[0]); bad+=1
        for x,y in zip(a,b):
            if x.count('**')!=y.count('**') and False: pass
        # ASCII digits check
        if re.search(r'[೦-೯]',full): print('kannada digit',a[0]); bad+=1
        # stray (A)-(D) mid-line
        for l in b:
            if not re.match(r'^\([A-D]\) ',l) and not l.startswith('ANS: ') and re.search(r'\([A-D]\)',l) and not l.startswith(('ಪ್ರತಿಪಾದನೆ (A):','ಕಾರಣ (R):')): print('stray',a[0],l[:60]); bad+=1
        if re.search(r'Q\{\{',''.join(a)) and ''.join(re.findall(r'Q\{\{[^}]*\}\}',''.join(a)))!=''.join(re.findall(r'Q\{\{[^}]*\}\}',full)): print('Qref',a[0]); bad+=1
print('bad',bad)

