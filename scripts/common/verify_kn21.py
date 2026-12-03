import sys
sys.stdout.reconfigure(encoding='utf-8')
import re,glob,sys,os
SP=sys.argv[1]
tot=0
for stem in ['213_a','214_a','214_b','215_a']:
    src=open(f'{SP}/m21/src_{stem}.txt',encoding='utf-8').read().split('\n')
    fs=sorted(glob.glob(f'{SP}/k21/src_{stem}_[0-9][0-9].txt'))
    kn=[]
    for f in fs: kn+=open(f,encoding='utf-8').read().split('\n')
    def stats(L):
        d={}
        d['hdr']=[l for l in L if l.startswith('=== ')]
        d['ans']=sum(l.startswith('ANS: ') for l in L)
        d['opt']=sum(bool(re.match(r'\([A-D]\) ',l)) for l in L)
        for p in 'EST': d[p]=sum(l.startswith(p+': ') for l in L)
        d['blank']=sum(l=='' for l in L)
        return d
    a,b=stats(src),stats(kn)
    ok = a['hdr']==b['hdr'] and all(a[k]==b[k] for k in ['ans','opt','E','S','T'])
    print(stem,len(fs),len(b['hdr']),'OK' if ok else 'MISMATCH',{k:(a[k],b[k]) for k in ['ans','opt','E','S','T']})
    tot+=len(b['hdr'])
    # per-entry checks
    ent=[];cur=None
    for l in kn:
        if l.startswith('=== '): cur=[l];ent.append(cur)
        elif cur is not None: cur.append(l)
    sent=[];cur=None
    for l in src:
        if l.startswith('=== '): cur=[l];sent.append(cur)
        elif cur is not None: cur.append(l)
    for e,s in zip(ent,sent):
        opts={}
        for l in e:
            m=re.match(r'\(([A-D])\) (.*)',l)
            if m: opts[m.group(1)]=m.group(2)
        for l in e:
            if l.startswith('ANS: '):
                m=re.match(r'ANS: \(([A-D])\) (.*)',l)
                if not m or opts.get(m.group(1))!=m.group(2): print('ANS mismatch',e[0])
        sa=[re.match(r'ANS: \((.)\)',l).group(1) for l in s if l.startswith('ANS: ')]
        ka=[re.match(r'ANS: \((.)\)',l).group(1) for l in e if l.startswith('ANS: ')]
        if sa!=ka: print('letter mismatch',e[0])
        # line structure
        def sig(L): return [ (l[:2] if l[:2] in('E:','S:','T:') else l[:4] if l.startswith('ANS:') else 'o' if re.match(r'\([A-D]\) ',l) else 'x') for l in L]
        # stem line count
        if len([l for l in s[1:] if not re.match(r'(\([A-D]\) |ANS:|E:|S:|T:|$)',l)]) != len([l for l in e[1:] if not re.match(r'(\([A-D]\) |ANS:|E:|S:|T:|$)',l)]): print('stem lines differ',e[0])
        for l in e:
            if l.startswith('T: '):
                labs=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',l)
                sl=[x for x in s if x.startswith('T: ')][0]
                if labs!=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',sl): print('T labels',e[0])
                if l.count(' || ')!=sl.count(' || '): print('sep',e[0])
        for l,t in zip([x for x in e if x[:2] in('E:','S:','T:')],[x for x in s if x[:2] in('E:','S:','T:')]):
            if l.count('**')!=t.count('**'): print('bold count',e[0],l[:30],l.count('**'),t.count('**'))
            if l.count('!!')!=t.count('!!'): print('!! count',e[0])
    alltext='\n'.join(kn)
    if '—' in alltext or '–' in alltext: print('dash found')
    if re.search(r'\((?:[A-D])\)',re.sub(r'^(\([A-D]\) |ANS: \([A-D]\) )','',alltext,flags=re.M)):
        for i,l in enumerate(kn):
            l2=re.sub(r'^(\([A-D]\) |ANS: \([A-D]\) )','',l)
            if re.search(r'\([A-D]\)',l2): print('stray (X):',l2[:60])
print('total',tot)

