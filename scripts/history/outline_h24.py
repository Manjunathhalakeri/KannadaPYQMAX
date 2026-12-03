import sys,re
f=sys.argv[1]; out=sys.argv[2]
L=open(f,encoding='utf-8').read().split('\n')
o=[];i=0;n=0
while i<len(L):
    l=L[i]
    if l.startswith('### '): o.append('\n'+l)
    elif l.startswith('=== '):
        n+=1
        gid=l[4:].split('|')[0].strip()
        stem=L[i+1][:110] if i+1<len(L) else ''
        ans=''
        j=i+1
        while j<len(L) and not L[j].startswith('==='):
            if L[j].startswith('ANS:'): ans=L[j][5:][:60];break
            j+=1
        o.append(f'{gid}: {stem} || {ans}')
    i+=1
o.append(f'TOTAL {n}')
open(out,'w',encoding='utf-8').write('\n'.join(o))
