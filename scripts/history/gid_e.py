import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
ids=set(sys.argv[2].split(','))
cur=None
for l in L:
    if l.startswith('=== '):
        cur=l[4:].split('|')[0].strip()
        if cur in ids: print('##',cur)
        continue
    if cur in ids and (l.startswith('E:') or l.startswith('ANS:')): print(l[:600])
