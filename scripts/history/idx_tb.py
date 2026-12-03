import sys,re
f=sys.argv[1]
L=open(f,encoding='utf-8').read().split('\n')
out=[]
i=0
while i<len(L):
    s=L[i]
    if s.startswith('### '): out.append(s)
    elif s.startswith('=== '):
        gid=s.split('|')[0][4:].strip()
        stem=L[i+1][:110]
        ans=''
        for j in range(i+1,min(i+15,len(L))):
            if L[j].startswith('ANS:'): ans=L[j][5:][:60];break
        out.append(f'{gid} {stem} => {ans}')
    i+=1
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
