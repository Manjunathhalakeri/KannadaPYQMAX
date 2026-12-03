import sys
src=sys.argv[1]; ids=sys.argv[2].split(','); out=open(sys.argv[3],'w',encoding='utf-8')
L=open(src,encoding='utf-8').read().split('\n')
cur=None
for l in L:
    if l.startswith('=== '): cur=l[4:].split('|')[0].strip()
    elif cur in ids and (l.startswith('E:') or l.startswith('S:')): out.write(cur+' '+l[:900]+'\n')
