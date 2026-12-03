import sys,re
src=open(sys.argv[1],encoding='utf-8').read()
ids=set(re.findall(r'^=== (\S+)',src,re.M))
ex=open(sys.argv[2],encoding='utf-8').read()
a=re.findall(r'^## after=(\S+)',ex,re.M)
print('blocks',len(a),'missing',[x for x in a if x not in ids],'dups',[x for x in set(a) if a.count(x)>1])
print('mindmaps',ex.count('@mindmap'),'tables',len(a)-ex.count('@mindmap'))
print('emdash', '\u2014' in ex, 'pipe in mm', any('|' in l for l in ex.split('\n') if l.startswith('- ') ))
for l in ex.split('\n'):
    if l.startswith('- '):
        lab,_,rest=l[2:].partition(':')
        if len(lab.split())>4: print('LONGLABEL',lab)
        for leaf in rest.split(';'):
            if len(leaf.split())>7: print('LONGLEAF',leaf)
