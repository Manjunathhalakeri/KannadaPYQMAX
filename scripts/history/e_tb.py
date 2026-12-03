import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[];gid=None
for s in L:
    if s.startswith('### '): out.append(s)
    elif s.startswith('=== '): gid=s.split('|')[0][4:].strip()
    elif s.startswith('E:'): out.append(gid+' '+s[3:][:520])
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
