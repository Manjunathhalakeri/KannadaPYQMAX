import sys,re
L=open(sys.argv[1],encoding='utf8').read().split('\n')
out=[];g=None;stem=None
for i,l in enumerate(L):
    if l.startswith('### '): out.append(l[:60])
    elif l.startswith('=== '):
        g=l[4:].split('|')[0].strip(); stem=L[i+1][:110]
    elif l.startswith('ANS:') and g:
        out.append(g+' '+stem+' => '+l[5:70]); g=None
open(sys.argv[2],'w',encoding='utf8').write('\n'.join(out))
