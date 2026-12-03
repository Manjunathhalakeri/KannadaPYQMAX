import sys,re
d=sys.argv[1]; ids=sys.argv[2].split(',')
L=open(d+'/src_H34.txt',encoding='utf-8').read().split('\n')
o=open(d+'/dump_tb.txt','w',encoding='utf-8')
cur=None
for l in L:
  if l.startswith('=== '): cur=l[4:].split('|')[0].strip(); 
  if cur in ids and (l.startswith('===') or l.startswith('E:') or l.startswith('S:')): o.write(l+'\n')
