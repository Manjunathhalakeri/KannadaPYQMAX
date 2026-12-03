import sys
sys.stdout.reconfigure(encoding='utf-8')
import re,sys
d=sys.argv[1]
src=open(d+r'\src_H30.txt',encoding='utf8').read()
ids=set(re.findall(r'^=== (\S+)',src,re.M))
order=re.findall(r'^=== (\S+)',src,re.M)
t=open(d+r'\extras_tb.md',encoding='utf8').read()
blocks=re.split(r'^## after=',t,flags=re.M)[1:]
seen=set();nt=nm=0;errs=[]
for b in blocks:
    lines=b.strip('\n').split('\n'); g=lines[0].strip()
    if g not in ids: errs.append('missing '+g)
    if g in seen: errs.append('dup '+g)
    seen.add(g)
    if not lines[1].startswith('### '): errs.append('title '+g)
    body=lines[2:]
    if '\u2014' in b or '\u2013' in b: errs.append('dash '+g)
    if body[0].startswith('@mindmap'):
        nm+=1
        br=[l for l in body[1:] if l.strip()]
        if not 3<=len(br)<=6: errs.append('branches %s %d'%(g,len(br)))
        if '|' in b: errs.append('pipe '+g)
        if len(body[0].split())-1>5: errs.append('center '+g)
        for l in br:
            if not l.startswith('- ') or ':' not in l: errs.append('fmt '+g+l); continue
            lab,lv=l[2:].split(':',1)
            if len(lab.split())>4: errs.append('label %s %s'%(g,lab))
            leaves=[x.strip() for x in lv.split(';')]
            if not 1<=len(leaves)<=4: errs.append('nleaves '+g+lab)
            for x in leaves:
                if len(x.split())>7: errs.append('leaf %s [%s] %d'%(g,x,len(x.split())))
    else:
        nt+=1
        rows=[l for l in body if l.startswith('|')]
        cols=len(rows[0].strip('|').split('|'))
        if not 2<=cols<=4: errs.append('cols '+g)
        for r in rows:
            if len(r.strip().strip('|').split('|'))!=cols: errs.append('rowcols '+g+r)
        if not 3<=len(rows)-2<=9: errs.append('rows %s %d'%(g,len(rows)-2))
print('tables',nt,'mindmaps',nm)
print('\n'.join(errs))

