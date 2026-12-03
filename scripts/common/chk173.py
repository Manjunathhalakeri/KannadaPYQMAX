import sys,glob,re,io
SP=sys.argv[1]
def ents(txt):
    out=[];cur=None
    for l in txt.split('\n'):
        l=l.rstrip('\r')
        if l.startswith('=== '):
            cur=[l];out.append(cur)
        elif cur is not None and l.strip(): cur.append(l)
    return out
src=ents(io.open(SP+'/parts17a/src_173_a.txt',encoding='utf-8').read())
fs=sorted(glob.glob(SP+'/parts17k/src_173_a_*.txt'))
tr=[]
for f in fs: tr+=ents(io.open(f,encoding='utf-8').read())
print(len(fs),len(src),len(tr))
for s,t in zip(src,tr):
    ok=s[0]==t[0] and len(s)==len(t)
    for a,b in zip(s,t):
        mm=re.match(r'(E: |T: |I: |S: |ANS: \(.\) |\(.\) |List-II?: |Codes)',a)
        if mm and not b.startswith(mm.group(0)): ok=False; print('P',t[0][:9])
        if a.count('**')!=b.count('**') or a.count('!!')!=b.count('!!'): ok=False
    opts=[l for l in t if re.match(r'\([A-D]\) ',l)]
    ans=[l for l in t if l.startswith('ANS: ')][0]
    m=re.match(r'ANS: \((.)\) (.*)',ans)
    om={l[1]:l[4:] for l in opts if l[1] in 'ABCD'}
    if not ok or len(opts)!=4 or om.get(m.group(1))!=m.group(2) or '—' in ''.join(t): print('BAD',t[0])
print('done')



