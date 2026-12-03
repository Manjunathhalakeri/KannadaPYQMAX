import sys,re
src,out=sys.argv[1],sys.argv[2]
L=open(src,encoding='utf-8').read().split('\n')
o=[];i=0;sec=''
while i<len(L):
    l=L[i]
    if l.startswith('### '): o.append(l[:60]); 
    elif l.startswith('=== '):
        gid=l[4:].split('|')[0].strip()
        stem=L[i+1][:110]
        ans=''
        j=i+1
        while j<len(L) and not L[j].startswith('==='):
            if L[j].startswith('ANS:'): ans=L[j][5:][:70]
            j+=1
        o.append(f'{gid} {stem} => {ans}')
    i+=1
open(out,'w',encoding='utf-8').write('\n'.join(o))
