import sys,re,glob
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
def stats(lines):
    d={}
    d['hdr']=sum(l.startswith('=== ') for l in lines)
    d['ans']=sum(l.startswith('ANS: ') for l in lines)
    d['opt']=sum(bool(re.match(r'\([A-D]\) ',l)) for l in lines)
    for p in 'EST': d[p]=sum(l.startswith(p+': ') for l in lines)
    return d
def entries(lines):
    out=[];cur=None
    for l in lines:
        if l.startswith('=== '): cur=[l];out.append(cur)
        elif cur is not None: cur.append(l)
    for e in out:
        while e and e[-1]=='': e.pop()
    return out
for stem in ['206_a','206_b']:
    src=open(f'{SP}/m20/src_{stem}.txt',encoding='utf-8').read().split('\n')
    ks=[]
    for f in sorted(glob.glob(f'{SP}/k20/src_{stem}_[0-9][0-9].txt')):
        ks+=open(f,encoding='utf-8').read().split('\n')
    print(stem,stats(src)==stats(ks),stats(ks))
    se=entries(src); ke=entries(ks)
    print(len(se),len(ke))
    for a,b in zip(se,ke):
        if a[0]!=b[0]: print('HDR',a[0])
        opts={re.match(r'\(([A-D])\) ',l).group(1):l[4:] for l in b if re.match(r'\([A-D]\) ',l)}
        m=re.match(r'ANS: \(([A-D])\) (.*)$',[l for l in b if l.startswith('ANS: ')][0])
        sm=re.match(r'ANS: \(([A-D])\) ',[l for l in a if l.startswith('ANS: ')][0])
        if m.group(1)!=sm.group(1): print('ANS letter',b[0])
        if opts.get(m.group(1))!=m.group(2): print('ANS MISMATCH',b[0])
        ta=[l for l in a if l.startswith('T: ')]; tb=[l for l in b if l.startswith('T: ')]
        pat=r'\*\*(?:Mnemonic|Elimination|Special point):\*\*|\|\|'
        if (ta and re.findall(pat,ta[0])!=re.findall(pat,tb[0])): print('T MISMATCH',b[0])
        f=lambda e:[l.split(' ')[0] if re.match(r'(\([A-D]\)|ANS:|E:|S:|T:)',l) else 'x' for l in e]
        if f(a)!=f(b): print('STRUCT',b[0])
        ja=' '.join(a);jb=' '.join(b)
        if ja.count('**')!=jb.count('**'): print('bold diff',b[0])
        if ja.count('!!')!=jb.count('!!'): print('!! diff',b[0])
        if re.findall(r'Q\{\{.*?\}\}',ja)!=re.findall(r'Q\{\{.*?\}\}',jb): print('Q',b[0])
    for l in ks:
        if '\u2014' in l: print('emdash')
        if re.search(r'\([A-D]\)',l) and not re.match(r'\([A-D]\) |ANS: \([A-D]\) ',l): print('stray:',l[:80])
