import sys,re,glob
sp=sys.argv[1]
src=open(sp+r'\parts17a\src_172_c.txt',encoding='utf-8').read().split('\n')
out=[]
for f in sorted(glob.glob(sp+r'\parts17k\src_172_c_0*.txt')):
    out+=open(f,encoding='utf-8').read().rstrip('\n').split('\n')+['']
out=out[:-1] if out and out[-1]=='' else out
def ents(L):
    e=[];c=None
    for l in L:
        if l.startswith('=== '): c=[l];e.append(c)
        elif c is not None: c.append(l)
    return e
a=ents(src);b=ents(out)
print(len(a),len(b))
for x,y in zip(a,b):
    assert x[0]==y[0],(x[0],y[0])
    pre=lambda E:[l[:3] if l[:2] in('E:','T:','I:','S:') else '' for l in E]
    ks=lambda E:[l[:2] for l in E if l[:2] in('E:','T:','I:','S:')]
    assert ks(x)==ks(y),x[0]
    assert [l[:3] for l in x if re.match(r'\([A-D]\) ',l)]==[l[:3] for l in y if re.match(r'\([A-D]\) ',l)],x[0]
    opts={l[:3]:l[4:] for l in y if re.match(r'\([A-D]\) ',l)}
    ans=[l for l in y if l.startswith('ANS: ')][0]
    m=re.match(r'ANS: \((.)\) (.*)',ans); assert opts['('+m.group(1)+')']==m.group(2),x[0]
    for mk in ('**','!!'):
        assert ''.join(x).count(mk)==''.join(y).count(mk),(x[0],mk)
    assert len(x)==len(y),(x[0],len(x),len(y))
    assert '—' not in ''.join(y)
print('ok', sum(l.startswith('ANS: ') for l in out), sum(l.startswith('ANS: ') for l in src))
