import sys,re
src=sys.argv[1]; out=sys.argv[2]
L=open(src,encoding='utf-8').read().split('\n')
o=[];i=0;stem=None
for k,l in enumerate(L):
    if l.startswith('### '): o.append(l)
    elif l.startswith('=== '):
        gid=l[4:].split('|')[0].strip(); o.append('@'+gid+' '+L[k+1][:160])
    elif l.startswith('ANS:'): o.append('  '+l[:120])
open(out,'w',encoding='utf-8').write('\n'.join(o))
