import re,sys,glob,os
SP=sys.argv[1]
def parse(lines):
    ents=[];cur=None
    for l in lines:
        l=l.rstrip('\n')
        if l.startswith('=== '):
            cur={'h':l,'opt':[],'ans':None,'E':0,'T':[],'S':0,'stem':[],'bad':[]};ents.append(cur);continue
        if cur is None: continue
        if re.match(r'^\([A-D]\) ',l): cur['opt'].append(l)
        elif l.startswith('ANS: '): cur['ans']=l
        elif l.startswith('E: '): cur['E']+=1
        elif l.startswith('S: '): cur['S']+=1
        elif l.startswith('T: '): cur['T'].append(l)
        elif l.strip()=='' : pass
        else: cur['stem'].append(l)
        if not l.startswith('(') and re.search(r'\([A-D]\)',l) and not l.startswith('ANS'): cur['bad'].append(l[:60])
        if '—' in l or '–' in l: cur['bad'].append('dash')
    return ents
tot=0
for stem in ['162_c','162_d','163_a']:
    src=parse(open(f'{SP}/m16/src_{stem}.txt',encoding='utf-8').read().split('\n'))
    ch=sorted(glob.glob(f'{SP}/k16/src_{stem}_[0-9][0-9].txt'))
    lines=[]
    for c in ch: lines+=open(c,encoding='utf-8').read().split('\n')
    out=parse(lines)
    print(stem,len(src),len(out),len(ch))
    tot+=len(out)
    for s,o in zip(src,out):
        id=s['h']
        if s['h']!=o['h']: print('HDR',id)
        if len(s['opt'])!=len(o['opt']) or [x[:4] for x in s['opt']]!=[x[:4] for x in o['opt']]: print('OPT',id)
        if len(s['stem'])!=len(o['stem']): print('STEM',id,len(s['stem']),len(o['stem']))
        if s['E']!=o['E'] or s['S']!=o['S'] or len(s['T'])!=len(o['T']): print('ESTL',id,s['E'],o['E'],s['S'],o['S'],len(s['T']),len(o['T']))
        if o['ans'] is None: print('NOANS',id)
        else:
            m=re.match(r'ANS: \(([A-D])\) (.*)$',o['ans'])
            opt=[x for x in o['opt'] if x[1]==m.group(1)]
            if not opt or opt[0][4:]!=m.group(2): print('ANSMISMATCH',id)
            sm=re.match(r'ANS: \(([A-D])\)',s['ans'])
            if sm.group(1)!=m.group(1): print('LETTER',id)
        for t_s,t_o in zip(s['T'],o['T']):
            ls=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',t_s); lo=re.findall(r'\*\*(Mnemonic|Elimination|Special point):\*\*',t_o)
            if ls!=lo or t_s.count(' || ')!=t_o.count(' || '): print('TLAB',id)
        if o['bad']: print('BAD',id,o['bad'])
    # bold counts
    def bc(f): return open(f,encoding='utf-8').read().count('**')
print('total',tot)
