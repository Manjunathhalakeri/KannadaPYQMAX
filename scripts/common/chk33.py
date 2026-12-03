import sys,re
src,ext,p2=sys.argv[1:4]
open(ext,'a',encoding='utf8').write(open(p2,encoding='utf8').read())
ids=set(re.findall(r'^=== (\S+)',open(src,encoding='utf8').read(),re.M))
t=open(ext,encoding='utf8').read()
a=re.findall(r'^## after=(\S+)',t,re.M)
print('blocks',len(a),'missing',[x for x in a if x not in ids],'dups',[x for x in set(a) if a.count(x)>1])
print('tables',len(re.findall(r'^\|---',t,re.M)),'mindmaps',len(re.findall(r'^@mindmap',t,re.M)))
print('emdash', '\u2014' in t)
for blk in t.split('## after=')[1:]:
    if '@mindmap' in blk:
        for l in blk.split('\n'):
            if l.startswith('- '):
                lab,_,leaves=l[2:].partition(': ')
                if ':' in lab or len(lab.split())>4 or '|' in l: print('BADLAB',l)
                for lf in leaves.split(';'):
                    if len(lf.split())>7: print('LONG',lf)
