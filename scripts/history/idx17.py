import sys,re
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[];i=0
while i<len(L):
    s=L[i]
    if s.startswith('### '): out.append(s[:60])
    elif s.startswith('=== '):
        gid=s[4:].split('|')[0].strip(); stem=L[i+1][:110]; ans=''
        j=i+1
        while j<len(L) and not L[j].startswith('==='):
            if L[j].startswith('ANS:'): ans=L[j][4:90]; break
            j+=1
        out.append(gid+' '+stem+' => '+ans)
    i+=1
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
