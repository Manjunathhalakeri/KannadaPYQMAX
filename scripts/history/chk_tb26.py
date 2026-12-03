import re,sys,io
d=sys.argv[1]
parts=[open(f'{d}/p{i}.md',encoding='utf-8').read().strip() for i in range(1,6)]
txt='\n\n'.join(parts)+'\n'
open(f'{d}/extras_tb.md','w',encoding='utf-8').write(txt)
src=open(f'{d}/src_H26.txt',encoding='utf-8').read()
ids=set(re.findall(r'^=== (\S+)',src,re.M))
a=re.findall(r'^## after=(\S+)',txt,re.M)
print('blocks',len(a),'missing',[x for x in a if x not in ids],'dups',[x for x in set(a) if a.count(x)>1])
print('mindmaps',txt.count('@mindmap'),'tables',len(a)-txt.count('@mindmap'))
print('emdash','\u2014' in txt or '\u2013' in txt)
for blk in txt.split('## after=')[1:]:
    L=blk.split('\n')
    if '@mindmap' in blk:
        br=[l for l in L if l.startswith('- ')]
        if not 3<=len(br)<=6: print('br',L[0],len(br))
        for b in br:
            if ':' not in b: print('nocolon',b); continue
            lab,leaves=b[2:].split(':',1)
            if len(lab.split())>4: print('lab',lab)
            lv=leaves.split(';')
            if len(lv)>4: print('leaves',b)
            for x in lv:
                if len(x.split())>7 or ':' in x or '|' in x: print('leaf',x)
    else:
        rows=[l for l in L if l.startswith('|')]
        n=len(rows)-2
        cols=rows[0].count('|')-1
        if not 3<=n<=9 or not 2<=cols<=4: print('tbl',L[0],n,cols)
        for r in rows:
            if r.count('|')-1!=cols: print('colmismatch',L[0],r[:40])
