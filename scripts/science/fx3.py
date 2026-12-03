import re,io,json,glob
d=json.load(open('fx_cand.json')); wide=d['wide']; book=d['book']
src={}
for f in glob.glob('au/in_S0[1-9]_*.txt'):
    t=io.open(f,encoding='utf-8').read()
    for b in re.split(r'\n(?==== )',t):
        m=re.match(r'=== (\w+) \| ',b)
        if m: src[m.group(1)]=b
order=[(c,i) for c in book for i in book[c] if i in wide]
B=90; n=0
for k in range(0,len(order),B):
    n+=1; out=[]
    for c,i in order[k:k+B]:
        b=src[i]; head=b.split('\n',1)[0]; ans=head.split('|')[2].strip()
        q,_,s=b.partition('SRC:')
        out.append('### %s %s ans=%s\n%s\nSOL: %s\n'%(i,c,ans,q.split('\n',1)[1].strip(),re.sub(r'\s+',' ',s)[:320]))
    io.open('fx/rv_%03d.txt'%n,'w',encoding='utf-8').write('\n'.join(out))
print('files',n)
