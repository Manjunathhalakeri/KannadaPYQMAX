import sys
ids=set(sys.argv[3].split(','))
L=open(sys.argv[1],encoding='utf8').read().split('\n')
out=[];g=None
for l in L:
    if l.startswith('=== '): g=l[4:].split('|')[0].strip()
    elif l.startswith('E:') and g in ids: out.append(g+' '+l[3:900])
open(sys.argv[2],'w',encoding='utf8').write('\n'.join(out))
